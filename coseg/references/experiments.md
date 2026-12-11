# 实验工作流

持续推进 Coseg 实验时读取本文件。以下事实于 2026-12-09 核对自服务器上的仓库；仓库更新后，以仓库根目录的 `AGENTS.md`、`实验要求.md`、`README.md` 和各入口的 `--help` 为准。发现本文件与仓库不符时，按仓库执行，并在回复中告诉 Senpe 哪一处需要更新（本 skill 所在目录对 agent 只读，不自行修改）。

## 1. 环境与位置

| 项 | 当前事实 |
|---|---|
| 算力机 | `server1`（2× RTX 4090，多人共用），`ssh server1` 经跳板自动连接；连不通时按 campus-gpu-jump 技能排查 |
| 仓库 | `server1:/home/wangshengping/co-seg-4090/Ccseg`，远端 `SenpeWang/Coseg`。`/home/wangshengping/co-seg` 挂载点核对时为空，不要在那里找代码 |
| 数据 | 仓库同级 `../dataset/{puma,CRAG,GlaS}`，由各配置的 `data.root` 指定 |
| 环境 | 仓库根目录执行 `source ./envrc.sh`（sp_mamba 环境） |
| GPU | **只能用物理 GPU0 或 GPU1 中的一张，不能同时占用两张**：`CUDA_VISIBLE_DEVICES=0` 或 `CUDA_VISIBLE_DEVICES=1`，进程内设备均为 `cuda:0`。不停止他人任务 |
| 项目级约束 | 仓库根 `AGENTS.md` 与 `实验要求.md`。与本 skill 冲突时以它们为准；修改 `AGENTS.md` 需 Senpe 同意 |

## 2. 代码地图

| 关心什么 | 看哪里 |
|---|---|
| 配置结构与校验 | `my_monai/config/schema.py`；预设 `configs/{puma,crag,glas}_selective.json` |
| 网络与两遍前向 | `my_monai/networks/nets/mutual_prompt_coseg.py`、`sam3_coseg.py`、`task_branch.py` |
| 通信、证据、需求、采用 | `my_monai/networks/blocks/`（`message.py`、`sp_encoder.py`、`selection.py`、`utility.py`、`evidence_router.py`、`condition_encoder.py`、`mask_decoder.py`） |
| 损失 | `my_monai/losses/coseg_total.py`（`task_loss` 为锁定的主任务损失） |
| 训练 / 评估引擎 | `my_monai/engines/trainer.py`、`my_monai/engines/evaluator.py` |
| 干预与诊断 | `my_monai/interventions.py`、`my_monai/diagnostics/{collaboration,dual_state}.py` |
| 锁定区 | `my_monai/postprocessing.py`（实例重建）、`my_monai/metrics/`、`my_monai/data/`、`my_monai/targets.py` |

**No-Comm 基线**：同一配置，仅 `model.communication.enabled` 设为 `false`。

**检查点选择口径**：验证时按 `evaluation.checkpoint_metrics`（当前 `semantic/dice` 0.5 + `instance/pq` 0.5）加权得分，分别保存 `best_dice.pth`、`best_dice_ema.pth`（得分最优）和 `best_loss*.pth`、`last.pth`。验证频率由 `training.validate_every` 控制。

## 3. 命令

均在仓库根目录、`source ./envrc.sh` 之后执行。

```bash
# 启动前：确认两张卡的占用、本项目是否已有任务在跑，选定其中一张
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv
ps aux | grep -E "train|evaluate|diagnose" | grep python | grep -v grep

# 训练（output_dir 必须是新目录，已存在会报错；train.log 由训练器写入运行目录）
CUDA_VISIBLE_DEVICES=<0|1> nohup python -u train.py --config <config.json> --epochs <N> \
    --device cuda:0 --output_dir outputs/train/<run_name> > /dev/null 2>&1 &

# 续训
CUDA_VISIBLE_DEVICES=<0|1> nohup python -u train.py --config <config.json> \
    --resume outputs/train/<run_name>/checkpoints/last.pth --device cuda:0 > /dev/null 2>&1 &

# 查看进度
tail -n 5 outputs/train/<run_name>/train.log; cat outputs/train/<run_name>/progress.json

# 评估（输出 metrics.json、per_image.csv、benchmark_report.md）
CUDA_VISIBLE_DEVICES=<0|1> python evaluate.py --checkpoint outputs/train/<run_name>/checkpoints/<ckpt>.pth \
    --split <val|test> --device cuda:0 --output_dir outputs/train/<run_name>/eval_<split>_<ckpt>

# 证据干预诊断（仅验证集；诊断配置需显式提供，格式见 README）
CUDA_VISIBLE_DEVICES=<0|1> python tools/evaluation/diagnose_collaboration.py --checkpoint <ckpt> \
    --output_dir outputs/train/<run_name>/diag_val --device cuda:0 --split val --diagnostic_config <diag.json>

# 双态分层、遮挡探针与空间解剖图
CUDA_VISIBLE_DEVICES=<0|1> python tools/evaluation/diagnose_dual_state.py --checkpoint <ckpt> \
    --output_dir outputs/train/<run_name>/dual_state_val --device cuda:0 --split val

# 与原论文表格对照
python tools/report_benchmark.py --metrics <metrics.json> --dataset <puma|crag|glas>

# 标注层面的跨任务依赖（只读统计，不训练、不进模型）
python tools/analysis/dataset_dependence.py --dataset <puma|glas|crag> --split train --output <dir>

# 多个 metrics.json 汇总为 CSV
python tools/evaluation/summarize_all_results.py --inputs <metrics.json ...> --output <out.csv>
```

**命名约定**（沿用仓库现状）：运行目录 `outputs/train/<dataset>_<epochs>e_<variant>`，如 `puma_300e_dual`、`puma_300e_nocomm`；评估、诊断结果放在对应运行目录下（`eval_test_best_dice`、`diag_val`、`dual_state_val`）。No-Comm 等派生配置放在 `outputs/` 下（已被 `.gitignore` 忽略），不在 `configs/` 中堆积变体。

## 4. 一轮实验的流程

1. **对齐现状**：读仓库根 `AGENTS.md`、`实验要求.md`、`git log`、`outputs/EXPERIMENTS.md`（实验台账，见第 5 节），确认上一轮的结论与待办。若项目文档对本轮有“不启停训练”“不新增长期任务”之类的限制，先向 Senpe 确认是否解除，不自行绕过。
2. **提出假设**：按 [thought_tree.md](thought_tree.md) 在机理空间做思维树发散、横向对抗与跨分支重组，避免在现有实现上陷入局部最优；写明本轮对应 SKILL.md 第三章的哪条思想、要检验的可证伪预测、什么结果会推翻它。先写预期，再跑实验。
3. **实现**：直接修改原项目，超参数进配置，不按数据集或实验名分支，不留临时脚本。
4. **结构验收**：用临时断言或正式入口，确认 SKILL.md 4.3 的结构不变量（因果隔离、零采用时 Pass2 精确等于 Pass1、可信性路径有梯度且不恒定饱和），并做小批量前后向检查。
5. **短轮趋势**：20 epochs 量级的短轮训练，同时跑同配置 No-Comm，对照 Pass1 / Pass2 与采用量（`semantic_use` / `instance_use`）的走势。短轮只用于淘汰明显无效的改动，不作为结论。
6. **完整训练**：与原论文一致为 300 epochs；协同模型与同配置 No-Comm 成对训练，关键结论需多随机种子（`--seed`）。
7. **选检查点**：只依据验证集得分（`metrics.jsonl` 中的 `score/*`）确定检查点类型，**确定后**才在测试集上评估一次。不得在测试集上比较多个检查点后再挑选。
8. **评估与诊断**：测试集评估得到最终指标与逐图结果；验证集上运行证据干预诊断与双态诊断；按 [evaluation.md](evaluation.md) 回答各项验证问题。
9. **对标**：按 [benchmarks.md](benchmarks.md) 的性能阶梯，先对照该数据集的本地复现基线，通过后再对照原论文。
10. **记录与决策**：把本轮写进台账；用 evaluation.md 第 7 节的上限阶梯定位瓶颈，决定下一轮假设。

## 5. 实验台账

每轮在 `outputs/EXPERIMENTS.md`（位于被忽略的 `outputs/` 下，不污染仓库）追加一条：

- 日期、commit、运行目录、配置差异、随机种子；
- 假设与对应思想、预先写下的可证伪预测；
- 结果：与 No-Comm、复现基线、原论文的对照，Pass1→Pass2 逐图改善 / 不变 / 退化数，诊断要点；
- 结论：预测是否成立；不成立时的瓶颈判断；
- 下一步。

没有实测的数据标为待补，不预填结论。

## 6. 运维纪律

- 启动长任务前先确认所选 GPU 有足够显存；本项目同一时间只占一张卡，已有任务在跑时排队等待，不在另一张卡上并行开新任务；多人共用，不终止他人进程。
- 长任务用 `nohup` 后台运行，用 `progress.json` 与 `train.log` 跟踪，不在前台阻塞。
- 运行目录不可复用；要重跑就换新名字，要接着跑就用 `--resume`。
- 本地生成后复制到远端的文件，远端检验完成后删除本地副本。
- 不提交、不推送；推送需 Senpe 明确同意。
