# 18. Vision, documents and voice

Azure's AI-103 exam gives 10–15% to computer vision, and more to speech and documents. Most business value sits in **documents**.

## Computer vision

| Task | Question it answers | Common measure |
|---|---|---|
| Classification | What is this? | Accuracy, F1 |
| Object detection | What is where? (boxes) | mAP, using **IoU**, the overlap between boxes |
| Segmentation | Which exact pixels? | IoU, Dice |
| OCR | What does it say? | Character error rate |
| Similarity search | What looks like this? | Recall@k |

- **YOLO family** for fast detection. Check the licence before commercial use
- **SAM** (Segment Anything) separates objects from a click or a prompt
- **CLIP** puts images and text in the same space, so you can search pictures with words
- **DINO** learns image features without labels
- Split data by *source*, such as patient, camera or site. Near-identical frames in both train and test are leakage

## Multimodal models

They accept images, and sometimes audio or video, alongside text. Good at describing and reading. Weak at exact counting, small text and precise positions.
- Images cost tokens, so resize them on purpose
- Ask for evidence, such as the page and region an answer came from
- **Text inside an image can carry an attack.** Treat it as untrusted, like any input

## Documents

1. Does the file already contain text? Then don't use OCR
2. Otherwise OCR with **layout analysis**, which keeps tables, columns and headings
3. Extract into a fixed schema, with a confidence for each field
4. Check with rules: do the lines add up to the total?
5. Send low-confidence cases to a person

Azure's service for this is **Content Understanding** in Foundry Tools. Older posts say Document Intelligence.
**Measure per field,** not per document. "95% accurate" can hide that the total is wrong one time in five.

## Generating images and video

Diffusion models, prompt-based editing, and **inpainting**, which changes only a masked area. For work use, add content filters, record where each image came from, and check rights.

## Voice

- **Pipeline:** speech to text → model → text to speech. Easy to debug and to swap parts
- **Speech to speech:** one model handles all of it. Faster and more natural, harder to inspect
- **Word error rate** measures transcription. Test with your users' accents, Hindi–English mixing and background noise
- **Latency:** people notice gaps beyond about a second. Stream every stage
- **Turn-taking:** detect when the speaker has finished, and stop talking when interrupted (**barge-in**)
- Tell people they're talking to an AI, and get consent before recording

## Classic language tasks

Classification, entity extraction, sentiment, summarising and translation still appear in posts and exams. A small fine-tuned encoder is often cheaper than a large model at high volume, so compare both.

**Build:** an invoice reader with totals checked, as one of the small builds. The voice assistant is a bonus boss.
