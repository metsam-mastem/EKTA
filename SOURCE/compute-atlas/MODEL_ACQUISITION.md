# Model acquisition notes

The GitHub source workflow does not download model weights. Use official `huggingface_hub.snapshot_download` or `hf download` with an immutable revision, explicit file filters, size preflight, local cache, authorized token for gated repositories, separate model/data license review and a no-network inference test. Documentation: https://huggingface.co/docs/huggingface_hub/guides/download and https://huggingface.co/docs/huggingface_hub/guides/manage-cache.

Candidates include the PDF model families (Qwen coder, Llama 3.2, DeepSeek R1 distill, FLUX, Wan, Whisper and TTS) plus vision and embedding models. Names do not imply availability, hardware suitability or commercial clearance.
