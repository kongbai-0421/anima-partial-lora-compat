"""Allow partial (truncated) Anima LoRAs to load in Forge Neo.

Some Anima LoRAs intentionally omit the last transformer blocks. Forge's
built-in mapper only knows a few full-layout conversions and rejects these
otherwise compatible files before the normal key matching can run.
"""

import logging
import re

logger = logging.getLogger("anima_partial_lora_compat")


def _is_partial_anima(lora: dict, blocks: int) -> bool:
    indexes = set()
    for key in lora:
        match = re.search(r"(?:lora_unet_blocks_|diffusion_model\.blocks\.)(\d+)", key)
        if match:
            indexes.add(int(match.group(1)))

    # Require a contiguous prefix (0..N), so an unrelated/malformed LoRA is
    # not silently accepted. The normal loader will match these keys directly.
    # This compatibility path is deliberately limited to the 28-block Anima
    # layout. Other layouts may require a real block-index remap.
    return blocks == 28 and bool(indexes) and indexes == set(range(max(indexes) + 1)) and max(indexes) + 1 < blocks


def _patched_process_anima(original):
    def process_anima(lora: dict, blocks: int) -> bool:
        if _is_partial_anima(lora, blocks):
            indexes = {int(m.group(1)) for k in lora if (m := re.search(r"(?:lora_unet_blocks_|diffusion_model\.blocks\.)(\d+)", k))}
            logger.info("Accepting partial Anima LoRA (%d blocks) for model (%d blocks)", len(indexes), blocks)
            return True
        return original(lora, blocks)

    return process_anima


try:
    import networks

    if not getattr(networks, "_partial_lora_compat_patched", False):
        networks.process_anima = _patched_process_anima(networks.process_anima)
        networks._partial_lora_compat_patched = True
        logger.info("Partial Anima LoRA compatibility enabled")
except Exception:
    logger.exception("Could not install partial Anima LoRA compatibility patch")
