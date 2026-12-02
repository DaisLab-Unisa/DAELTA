# Detector checkpoints and fine-tuning

## The paper's local black-box evaluation

The eight detectors listed below are the panel assembled by the authors for the paper’s [local transferability evaluation](../results/baseline_comparison_asr.csv). The team selected and fine-tuned six architectures for real/fake classification: Xception, F3-Net, UCF, EfficientNet-B4, SPSL, and DINOv2. For ResNet-50 and DenseNet-121 RGB, the team used checkpoints supplied by the AADD 2025 organizers. These eight models are described as black-box because they were used only to evaluate the resulting images.

The **official AADD 2026 leaderboard** used six undisclosed organizer checkpoints, separate from the eight models listed here. ViT-B/16 and DenseNet121-DCT were the two reference detectors made available to AADD 2026 participants. For questions about the official leaderboard models, contact the [AADD 2026 organizers](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/) at `challenge.dff@gmail.com`.

| Detector | Checkpoint used for the paper | Availability |
| --- | --- | --- |
| Xception | Fine-tuned by the team (`xception_best.pth`) | Fine-tuned checkpoint unavailable. [DeepfakeBench weights before team fine-tuning](https://github.com/SCLBD/DeepfakeBench/releases/download/v1.0.1/xception_best.pth) |
| F3-Net | Fine-tuned by the team (`f3net_best.pth`) | Fine-tuned checkpoint unavailable. [DeepfakeBench weights before team fine-tuning](https://github.com/SCLBD/DeepfakeBench/releases/download/v1.0.1/f3net_best.pth) |
| UCF | Fine-tuned by the team (`ucf_best.pth`) | Fine-tuned checkpoint unavailable. [DeepfakeBench weights before team fine-tuning](https://github.com/SCLBD/DeepfakeBench/releases/download/v1.0.1/ucf_best.pth) |
| EfficientNet-B4 | Fine-tuned by the team (`effnb4_best.pth`) | Fine-tuned checkpoint unavailable. [DeepfakeBench weights before team fine-tuning](https://github.com/SCLBD/DeepfakeBench/releases/download/v1.0.1/effnb4_best.pth) |
| SPSL | Fine-tuned by the team (`spsl_best.pth`) | Fine-tuned checkpoint unavailable. [DeepfakeBench weights before team fine-tuning](https://github.com/SCLBD/DeepfakeBench/releases/download/v1.0.1/spsl_best.pth) |
| ResNet-50 | `resnet50.pth`, supplied by the AADD 2025 organizers | See the [official AADD 2025 download instructions](https://github.com/mfs-iplab/aadd-2025/blob/main/.models/README.md). |
| DenseNet-121 (RGB) | `densenet121.pth`, supplied by the AADD 2025 organizers | See the [official AADD 2025 download instructions](https://github.com/mfs-iplab/aadd-2025/blob/main/.models/README.md). |
| DINOv2 | Fine-tuned by the team (`dinov2_full_best.pth`) | Fine-tuned checkpoint unavailable. [Archived evaluation results](../results/baseline_comparison_asr.csv) |

The six fine-tuned checkpoints used in the paper are no longer available in the project archive. The five reference files retained by the team match the [DeepfakeBench v1.0.1 release](https://github.com/SCLBD/DeepfakeBench/releases/tag/v1.0.1) byte for byte, as verified against the [SHA-256 checksums](deepfakebench-v1.0.1.sha256). The retained scripts for UCF, EfficientNet-B4 and SPSL load these reference weights before fine-tuning and save the resulting checkpoints separately. Results obtained with the public reference weights should be reported as a separate evaluation.

The AADD 2025 organizers distributed the two RGB checkpoints with the challenge materials. If the official download requires access, use the contact listed on the [AADD 2025 challenge page](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2025/). The DenseNet-121 RGB checkpoint is distinct from the DenseNet121-DCT checkpoint released to AADD 2026 participants.

## Obtaining the organizer-supplied weights

- **ResNet-50 and DenseNet-121 RGB:** follow the [AADD 2025 weights instructions](https://github.com/mfs-iplab/aadd-2025/blob/main/.models/README.md) and request `resnet50.pth` and `densenet121.pth` if the organizer folder is access-controlled.
- **ViT-B/16 and DenseNet121-DCT:** these were the two detectors distributed to AADD 2026 participants. The [AADD 2026 challenge page](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/) provides the contact for requesting the participant materials.

## Fine-tuning procedure documented in the archive

The retained training scripts cover **UCF, EfficientNet-B4, and SPSL**. Each script loads the corresponding DeepfakeBench reference checkpoint and adapts the detector to binary face classification. Authentic images have label `0` and fake images have label `1`.

1. **Prepare the data.** The scripts check that images can be opened, shuffle the two classes separately, and downsample the larger class to match the smaller one. They then split each class by image into training, validation, and test partitions. The defaults are 80% training, 15% validation, and 5% testing, with seed `42`.
2. **Prepare the inputs.** Images are resized to `256 × 256` by default and normalized to `[-1, 1]`. EfficientNet-B4 and SPSL use RGB, while the UCF script keeps OpenCV’s BGR channel order to match its DeepfakeBench implementation. Random horizontal flips, small rotations, blur, brightness and contrast changes, and JPEG compression are applied only to the training partition.
3. **Fine-tune the classifier.** The scripts use cross-entropy and Adam with an initial learning rate of `1e-4`, weight decay of `5e-4`, batch size `32`, and cosine learning-rate decay over a maximum of `30` epochs. They retain the checkpoint with the highest validation ROC-AUC and restore it for testing on the held-out partition. Early stopping defaults to 10 epochs without improvement for UCF and 15 for EfficientNet-B4 and SPSL.

These settings are the defaults in the archived scripts. The original image manifests, split memberships, and command-line overrides are unavailable, so the exact runs cannot be verified from the archive. For **Xception** and **F3-Net**, the archive contains evaluation scripts but no complete model-specific training recipe. For **DINOv2**, it records the checkpoint used for evaluation, but it does not retain the checkpoint or its complete fine-tuning configuration.

## Training replacement detectors

Section 4.4 of the [paper](https://doi.org/10.1145/3767308.3837703) identifies the detector architectures. The available training details support a new detector benchmark, with the original checkpoint, run arguments and data splits still needed for an exact replication.

1. For the five DeepfakeBench models, obtain the matching detector implementation from the [upstream repository](https://github.com/SCLBD/DeepfakeBench) and initialize it with the reference checkpoint linked above. Preserve the architecture-specific preprocessing and classifier head when loading the weights.
2. Obtain labeled real and fake face images suitable for binary classification through their data providers. Use disjoint training, validation and test sets and reserve the AADD 2026 evaluation images for testing. Record the sources, split and preprocessing with the new checkpoint.
3. Fine-tune the detector using the [DeepfakeBench training documentation](https://github.com/SCLBD/DeepfakeBench/blob/main/README.md#5-training-optional). Use the appropriate detector configuration. Select the checkpoint by validation ROC-AUC and report test results under the new checkpoint identity.

For **DINOv2**, a new binary detector can be trained using an [official DINOv2 backbone](https://github.com/facebookresearch/dinov2) and labeled real/fake images. Report the backbone variant and training setup with any replacement checkpoint so that its results can be interpreted separately.
