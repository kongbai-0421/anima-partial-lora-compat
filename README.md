# Anima Partial LoRA Compatibility

允许 Forge Neo 加载只包含连续前置 blocks 的 Anima LoRA（例如 `blocks_0`–`blocks_18`）到更大的 Anima 模型。

安装后重启 Forge Neo 即可。插件没有 WebUI 面板，会在启动阶段自动加载；除非使用 `--disable-extension`，否则默认启用。

当前仅放行 28-block Anima 模型上的连续前置 block LoRA（如 `blocks_0`–`blocks_18`）。完整 LoRA 和其他模型仍由 Forge 原生逻辑处理。
