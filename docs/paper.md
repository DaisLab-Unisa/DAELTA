# Paper guide

## Method and research question

Sections 1 and 2 of the [paper](https://doi.org/10.1145/3767308.3837703) introduce the problem of transfer across detectors trained to identify synthetic faces. Section 3 asks whether a prior learned from authentic faces can change how several detector families classify the same input without parameters or feedback from those detectors during the transformation.

The real-face prior comes from a selected FFHQ subset. The autoencoder combines spatial features from an RGB branch with frequency features from a log-scaled DCT branch. It learns to reconstruct authentic faces using structural, perceptual and pixel-wise losses. The architecture diagram in the paper shows the role of the real-face subset and how the branches share a decoder.

## Evaluation design

Section 4 evaluates the resulting images on the 1,600 synthetic faces in the AADD 2026 test set. Real images used to train the autoencoder and real reference images used for metric computation serve separate roles from the synthetic test set. Data access is handled by the original providers. See the [challenge page](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/), [FFHQ](https://github.com/NVlabs/ffhq-dataset), [VGGFace2](https://github.com/ox-vgg/vgg_face2) and the paper’s references for CelebA-HQ.

The local benchmark uses two detectors released to AADD 2026 participants and eight detectors for the transfer comparison. The three gradient-based baselines are PGD, APGD and MI-FGSM. The organizers ran a separate leaderboard evaluation on six withheld detectors with post-processing. The [detector inventory](detectors.md) explains the origin and availability of each model.

## Findings and limitations

The [loss weighting](../results/loss_weighting.csv) and [architecture and training-set size](../results/architecture_and_training_set_size.csv) ablations show how the training loss, the two branches and the amount of authentic training data affect the balance between perceptual quality and detector outcomes. The [training data comparison](../results/training_data_sources.csv) covers FFHQ, VGGFace2, CelebA-HQ and a mixture of the three. Among the sources tested, FFHQ had the highest local score on the two organizer-supplied detectors.

The [local scores and perceptual quality](../results/local_scores_and_perceptual_quality.csv) describe the trade-off for the selected configuration. The [baseline comparison](../results/baseline_comparison_asr.csv) reports classification outcomes at a fixed decision point, while [detector FDR and ROC-AUC](../results/detector_fdr_and_roc_auc.csv) track operating-point behavior and discrimination across thresholds. DINOv2 was substantially more resistant in this evaluation than most of the other detectors. Section 5 discusses extending the study to video and investigating behavior under further post-processing.
