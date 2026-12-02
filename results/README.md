# Evaluation results

The CSV files preserve the experiments reported in the [published paper](https://doi.org/10.1145/3767308.3837703). The FDR and ROC-AUC metrics come from their own archived evaluation export.

For the selected FFHQ configuration, the archived ablation exports report white-box ASR values of 95.88% and 89.25%. The published ablations and baseline comparison use 96.12% and 93.44%, which agree with the archived baseline comparison on 1,600 images. The CSVs preserve those published ASR values and keep the FDR and ROC-AUC exports separate.

## Loss weighting

The [loss ablation](loss_weighting.csv) compares weights on `1 − SSIM`, LPIPS and pixel-wise MSE.

## Architecture and training-set size

The [architecture and size ablation](architecture_and_training_set_size.csv) compares the Pixel-only, DCT-only and dual-branch models across the FFHQ training subsets. The reported FFHQ fractions label the published subsets. The paper describes the selection percentiles separately.

## Local scores and perceptual quality

The [main evaluation](local_scores_and_perceptual_quality.csv) gives the local scores for the two white-box and eight black-box detectors, and the perceptual metrics SSIM, PSNR, LPIPS and FID. Standard deviations and the PSNR unit (dB) are explicit in the column names. The official leaderboard used a separate evaluation with six withheld detectors and post-processing.

## Training data sources

The [data-source ablation](training_data_sources.csv) compares FFHQ, VGGFace2, CelebA-HQ and their mixture. The CSV retains the published `CelebA` label for CelebA-HQ. These sources pertain to the autoencoder.

## Baseline comparison and transferability

The [archived counts](baseline_comparison_counts.csv) record the number of transformed fake images predicted as real. The five DeepfakeBench rows were aggregated from archived per-image predictions. The other five were reconstructed from archived ASR and test-set size. Each cell has a denominator of 1,600 images. The [baseline comparison](baseline_comparison_asr.csv) preserves the published percentages, and the verification script checks them against the unrounded ratios within 0.005 percentage points.

For DINOv2, the comparison reports 5.13% (82/1,600). The discussion also gives 3.73% (51/1,369) under a protocol restricted to the original fake images DINOv2 correctly detected.

## Detector FDR and ROC-AUC

The [detector metrics](detector_fdr_and_roc_auc.csv) are expressed as fractions from 0 to 1. FDR measures the fraction of fake inputs identified as fake at the evaluation decision rule. ROC-AUC combines real and fake inputs, with fake as the positive class. The FDR and ASR values come from separate evaluations and have to be interpreted under their respective protocols.
