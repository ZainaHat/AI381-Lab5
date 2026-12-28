# CPU only; model weights are baked in so a cold start does not download them.
ARG VLLM_CPU_IMAGE=vllm/vllm-openai-cpu:latest-x86_64
FROM ${VLLM_CPU_IMAGE}
ENV VLLM_CPU_KVCACHE_SPACE=1 OMP_NUM_THREADS=2 VLLM_CPU_OMP_THREADS_BIND=auto HF_HOME=/opt/hf
RUN python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen3-0.6B', allow_patterns=['*.json','*.safetensors','*.txt','*.model','*.jinja'], local_dir='/opt/model')"
EXPOSE 8000
CMD ["/opt/model", "--served-model-name", "Qwen/Qwen3-0.6B", "--host", "0.0.0.0", "--port", "8000", "--dtype", "bfloat16", "--max-model-len", "1024", "--max-num-seqs", "4", "--max-num-batched-tokens", "1024", "--enforce-eager"]
