import runpod
import time
import torch

def handler(job):
    job_input = job["input"]
    return {"status": "ok", "received": job_input}

runpod.serverless.start({"handler": handler})
