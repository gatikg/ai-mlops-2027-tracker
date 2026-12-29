# 17. Deep learning and PyTorch in practice

About a third of AI engineering posts in one 2026 study asked for PyTorch. You need to write and debug a training loop, not invent new architectures.

## The ideas

- **Tensor:** an array with a shape, a type and a device. Most bugs are a wrong shape, so print shapes first.
- **Forward pass, loss, backward pass:** predict, measure the error, then work out how each weight contributed (backpropagation, which is the chain rule).
- **Optimiser:** the rule for moving weights. **AdamW** is the usual default. SGD with momentum is still common for vision.
- **Learning rate:** the setting that matters most. Warm up, then decay. Too high and the loss jumps or becomes NaN.
- **Regularisation:** dropout, weight decay, data augmentation, early stopping.
- **Normalisation:** batch norm in many image networks, layer norm or RMSNorm in transformers.
- **Residual connections:** add the input back to the output, so gradients survive deep stacks.

## The loop you must be able to write

```python
model.train()
for x, y in loader:
    x, y = x.to(device), y.to(device)
    optimizer.zero_grad(set_to_none=True)
    with torch.autocast(device_type=device, dtype=torch.bfloat16):
        loss = loss_fn(model(x), y)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    optimizer.step()
    scheduler.step()
```

For validation, use `model.eval()` with `torch.inference_mode()`. Forgetting either is a classic interview trap.

**Your own dataset:** a class with `__len__` and `__getitem__`. The `DataLoader` handles batching, shuffling and worker processes. If the GPU sits idle, the loader is often the bottleneck.

## When training goes wrong

| What you see | Check first |
|---|---|
| Loss doesn't move | Can it memorise **one batch**? If not, there's a bug |
| Loss becomes NaN | Learning rate, bad inputs, 16-bit overflow |
| Train good, validation bad | Overfitting, or the two sets are prepared differently |
| Out of memory | Smaller batch with gradient accumulation, mixed precision, checkpointing |
| Different result each run | Seeds, data order, non-deterministic operations |

## More than one GPU

- **DDP** (distributed data parallel): each GPU holds the whole model, sees different data, and gradients are averaged. Start here
- **FSDP** (fully sharded): the model's weights are split across GPUs too. For models that don't fit on one
- **Tensor and pipeline parallelism:** split inside a layer, or by groups of layers
- **Mixed precision:** compute in 16-bit to save memory and time, keeping sensitive steps in 32-bit

## Architectures to know

| Type | Idea | Used for |
|---|---|---|
| **CNN** | Small filters slide over an image | Vision with limited data, small devices |
| **Vision transformer (ViT)** | Cuts an image into patches and applies attention | Vision with lots of data or a pretrained model |
| **Encoder** (BERT family) | Reads both directions | Classification, embeddings, reranking |
| **Decoder** (GPT family) | Predicts the next token | Generation |
| **Diffusion** | Learns to remove noise step by step | Image, audio and video generation |
| **RNN, LSTM** | Carries a state along a sequence | Mostly history, still asked about |

**Transfer learning:** start from a pretrained model, freeze most of it, train a new head, then unfreeze slowly. Nearly always better than starting from zero.

## The Hugging Face tools

`transformers` (models), `datasets` (data), `tokenizers`, `accelerate` (multi-GPU without rewriting), `peft` (LoRA), `trl` (preference and reinforcement training), and the Hub for sharing. Publish one small model with an honest **model card**.

**TensorFlow and Keras** still run in many companies. Know that `model.fit` hides the loop above, and that Keras 3 can run on PyTorch.

## Making a model smaller and faster

- **Quantisation:** fewer bits per weight. Test quality on *your* task afterwards
- **Distillation:** a small student learns from a large teacher's outputs
- **Pruning:** remove weights that matter little
- **ONNX:** a common file format, so a model can run outside Python
- **TensorRT:** NVIDIA's compiler for fast inference on its GPUs
- **`torch.compile`:** speeds up a model with one line, after a slow first run

**Build:** train a tiny character-level GPT on one text file. Then add a KV cache and prove the output is the same. Project 6 fine-tunes a real one.
