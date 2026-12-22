# 实验工作流

以下路径与命令于 2026-12-09 核对自服务器仓库。若与仓库根 `AGENTS.md`、`实验要求.md`、`README.md` 或入口 `--help` 不符，以仓库为准，并在回复中提醒 Senpe 更新（本目录对 agent 只读，不自行修改）。

## 1. 环境与位置

| 项 | 当前事实 |
|---|---|
| 算力机 | `server1`（2× RTX 4090，多人共用），`ssh server1` 经跳板连接；不通时查 `campus-gpu-jump` 技能 |
| 仓库 | `server1:/home/wangshengping/co-seg-4090/Ccseg`，远端 `SenpeWang/Coseg`。`/home/wangshengping/co-seg` 核对时为空，勿在那里找代码 |
| 数据 | 仓库同级 `../dataset/{puma,CRAG,GlaS}`，由配置 `data.root` 指定 |
| 环境 | 仓库根目录执行 `source ./envrc.sh`（`sp_mamba` 环境） |
| GPU | **单次仅用 GPU0 或 GPU1 其中一张**：`CUDA_VISIBLE_DEVICES=0` 或 `1`，进程内设备均为 `cuda:0`。不停止他人任务 |
| 项目级约束 | 仓库根 `AGENTS.md` 与 `实验要求.md` 优先于本 skill。改 `AGENTS.md` 需 Senpe 同意 |

## 2. 代码地图

| 模块 | 路径 |
|---|---|
| 配置与预设 | `my_monai/config/schema.py`；`configs/{puma,crag,glas}_selective.json` |
| 网络与两遍前向 | `my_monai/networks/nets/{mutual_prompt_coseg,sam3_coseg,task_branch}.py` |
| 通信、证据、需求、采用 | `my_monai/networks/blocks/{message,sp_encoder,selection,utility,evidence_router,condition_encoder,mask_decoder}.py` |
| 损失 | `my_monai/losses/coseg_total.py`（`task_loss` 为锁定主任务损失） |
| 训练与评估引擎 | `my_monai/engines/{trainer,evaluator}.py` |
| 干预与诊断 | `my_monai/interventions.py`、`my_monai/diagnostics/{collaboration,dual_state}.py` |
| 锁定区 | `my_monai/postprocessing.py`、`my_monai/metrics/`、`my_monai/data/`、`my_monai/targets.py` |

No-Comm 基线为同一配置设 `model.communication.enabled: false`。检查点文件为 `best_dice.pth`、`best_dice_ema.pth`、`best_loss*.pth` 与 `last.pth`，验证频率由 `training.validate_every` 控制（选模口径见 [evaluation.md](evaluation.md) 第 8 节）。

## 3. 常用命令

均在仓库根目录、`source ./envrc.sh` 后执行。

```bash
# 查卡与在跑任务
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv
ps aux | grep -E "train|evaluate|diagnose" | grep python | grep -v grep

# 训练（output_dir 须为新目录；日志由训练器写入 train.log）
CUDA_VISIBLE_DEVICES=<0|1> nohup python -u train.py --config <config.json> --epochs <N> \
    --device cuda:0 --output_dir outputs/train/<run_name> > /dev/null 2>&1 &

# 续训
CUDA_VISIBLE_DEVICES=<0|1> nohup python -u train.py --config <config.json> \
    --resume outputs/train/<run_name>/checkpoints/last.pth --device cuda:0 > /dev/null 2>&1 &

# 进度
tail -n 5 outputs/train/<run_name>/train.log; cat outputs/train/<run_name>/progress.json

# 评估（输出 metrics.json、per_image.csv、benchmark_report.md）
CUDA_VISIBLE_DEVICES=<0|1> python evaluate.py --checkpoint outputs/train/<run_name>/checkpoints/<ckpt>.pth \
    --split <val|test> --device cuda:0 --output_dir outputs/train/<run_name>/eval_<split>_<ckpt>

# 证据干预诊断（仅验证集，需显式提供诊断配置）
CUDA_VISIBLE_DEVICES=<0|1> python tools/evaluation/diagnose_collaboration.py --checkpoint <ckpt> \
    --output_dir outputs/train/<run_name>/diag_val --device cuda:0 --split val --diagnostic_config <diag.json>

# 双态分层、遮挡探针与空间解剖图（仅验证集）
CUDA_VISIBLE_DEVICES=<0|1> python tools/evaluation/diagnose_dual_state.py --checkpoint <ckpt> \
    --output_dir outputs/train/<run_name>/dual_state_val --device cuda:0 --split val

# 原论文表格对照
python tools/report_benchmark.py --metrics <metrics.json> --dataset <puma|crag|glas>

# 标注层跨任务依赖（只读）
python tools/analysis/dataset_dependence.py --dataset <puma|glas|crag> --split train --output <dir>

# 汇总多个 metrics.json
python tools/evaluation/summarize_all_results.py --inputs <metrics.json ...> --output <out.csv>
```

运行目录命名为 `outputs/train/<dataset>_<epochs>e_<variant>`（如 `puma_300e_dual`、`puma_300e_nocomm`）。评估和诊断放在对应运行目录下。派生配置放在已被忽略的 `outputs/` 下，不堆进 `configs/`。

## 4. 一轮实验流程

1. **对齐现状**：读 `AGENTS.md`、`实验要求.md`、`git log`、`outputs/EXPERIMENTS.md`。若项目文档禁止启停训练或新增长期任务，先向 Senpe 确认。
2. **提出假设**：按 [thought_tree.md](thought_tree.md) 发散与对抗后，写明对应的创新思想、可证伪预测及推翻条件。先写预期，再跑实验。
3. **实现**：直接改原项目，超参进配置，不按数据集/实验名写分支，不留临时脚本。
4. **结构验收**：按 [SKILL.md](../SKILL.md) 4.3 核查结构不变量，并跑小批量前后向检查。
5. **短轮趋势**：跑约 20 epochs 及其 No-Comm 对照，看 Pass1 / Pass2 和采用量（`semantic_use` / `instance_use`）走势，仅用于淘汰明显无效改动。
6. **完整训练**：300 epochs，协同模型与同配置 No-Comm 成对训练；关键结论补多种子（`--seed`）。
7. **选模与评估**：按 [evaluation.md](evaluation.md) 第 8 节仅凭验证集选定检查点后测一次测试集；在验证集运行证据干预与双态诊断，并按 evaluation.md 判读。
8. **对标**：按 [benchmarks.md](benchmarks.md) 性能阶梯，先过本地复现基线门槛，再对比原论文。
9. **记账与决策**：更新台账，用 evaluation.md 第 7 节定位瓶颈并拟定下一轮假设。

## 5. 实验台账

每轮追加到 `outputs/EXPERIMENTS.md`（不进 git）：
- 日期、commit、运行目录、配置差异、随机种子；
- 假设、对应思想、预先写下的可证伪预测；
- 结果：对照 No-Comm / 复现基线 / 原论文，Pass1 到 Pass2 逐图改善/不变/退化数，诊断要点；
- 结论：预测是否成立，不成立时的瓶颈判断；
- 下一步。

未实测的数据标“待补”，不预填结论。

## 6. 运维纪律

- 启动前确认选定 GPU 显存充足；本项目同时只占一张卡，有任务在跑就排队。不终止他人进程。
- 长任务用 `nohup` 后台运行，用 `progress.json` 与 `train.log` 跟踪。
- 运行目录不可复用：重跑换新名，续训用 `--resume`。
- 本地生成并复制到远端的文件，远端校验完成后删除本地副本。
- 不擅自提交或推送；推送需 Senpe 明确同意。
