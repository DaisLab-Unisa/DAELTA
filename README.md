# DÆLTA: Manifold-Guided Adversarial Attack of Deepfake Detectors via Dual-Branch Autoencoder Projection

> **34th ACM International Conference on Multimedia (MM ’26)** · November 10–14, 2026 · Rio de Janeiro, Brazil
>
> DOI: [10.1145/3767308.3837703](https://doi.org/10.1145/3767308.3837703)

## Authors

Stefano Cirillo, Luigi Di Biasi, Giuseppe Genito, Antonio Landi, Mattia Maucioni, Dorotea Serrelli, and Giandomenico Solimando. All authors are affiliated with the Department of Computer Science, University of Salerno.

## Abstract

DÆLTA studies whether a real-face prior learned by an autoencoder transfers across deepfake detectors. The method is independent of the detector during image transformation. In the local evaluation, its attack success rate exceeded 86% on six of eight black-box detectors. The [paper guide](docs/paper.md) covers the experimental design and findings.

## Architecture

The dual-branch autoencoder learns from a curated subset of authentic FFHQ faces. The RGB branch captures spatial information and the DCT branch captures frequency-domain information. The branches share a decoder, and reconstruction training accounts for structural similarity, perceptual similarity and pixel error. The [paper](https://doi.org/10.1145/3767308.3837703) contains the architecture diagram and method description.

### Training and inference

The repository includes source [files](daelta) for training and inference with the DÆLTA architecture. The trained DÆLTA weights used in the paper are available through this [link](https://huggingface.co/mcnmtt/daelta/resolve/main/daelta.pth?download=true).

## Results

### Main results

The local evaluation scored 2,003.41 on the two white-box detectors and 6,970.30 on the eight black-box detectors. Mean SSIM was 0.7513, mean PSNR was 15.97 dB, mean LPIPS was 0.3906, and FID was 186.49. The [local scores and perceptual quality](results/local_scores_and_perceptual_quality.csv) file includes the standard deviations.

FakeBusters@UNISA placed first in the [official AADD 2026 Grand Challenge](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/) with a score of 5,561.78. The organizers used a separate protocol with six withheld detectors and post-processing.

### Ablation studies

- [Loss weighting](results/loss_weighting.csv) compares how the reconstruction loss balances structural, perceptual and pixel-wise terms.
- [Architecture and training-set size](results/architecture_and_training_set_size.csv) compares the Pixel-only, DCT-only and dual-branch variants across FFHQ subsets.
- [Training data sources](results/training_data_sources.csv) compares FFHQ, VGGFace2, CelebA-HQ and a mixture of the three.

### Baseline comparison and transferability

[Per-detector ASR](results/baseline_comparison_asr.csv) compares DÆLTA with PGD, APGD and MI-FGSM. DÆLTA had the highest ASR on seven of eight transfer detectors. DINOv2 was the exception. [FDR and ROC-AUC](results/detector_fdr_and_roc_auc.csv) summarize detector performance before and after transformation.

Use Python from the repository root to check the published percentages against the [archived aggregate counts](results/baseline_comparison_counts.csv).

```bash
python scripts/summarize_asr.py
```

See the [results notes](results/README.md) for metric definitions and differences between evaluation exports.

## Detector checkpoints

The [detector inventory and fine-tuning guide](docs/detectors.md) explains how to request the organizer-supplied weights, obtain the public DeepfakeBench initialization weights, and train replacement detectors. It records which original checkpoints are unavailable, including the fine-tuned DINOv2 checkpoint.

## Datasets

The study used a curated subset of [FFHQ](https://github.com/NVlabs/ffhq-dataset) as the principal source of authentic faces and the 1,600 synthetic images supplied by the [AADD 2026 organizers](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/) for evaluation. Dataset and model access remain with their original providers. This repository contains documentation, aggregate results and an offline evaluation check.

## Citation

Please cite the [ACM Multimedia 2026 paper](https://doi.org/10.1145/3767308.3837703) when using these artifacts.

```bibtex
@inproceedings{cirillo2026daelta,
  author    = {Cirillo, Stefano and Di Biasi, Luigi and Genito, Giuseppe and
               Landi, Antonio and Maucioni, Mattia and Serrelli, Dorotea and
               Solimando, Giandomenico},
  title     = {Manifold-Guided Adversarial Attack of Deepfake Detectors via
               Dual-Branch Autoencoder Projection},
  booktitle = {Proceedings of the 34th ACM International Conference on Multimedia},
  year      = {2026},
  pages     = {17483--17489},
  publisher = {ACM},
  doi       = {10.1145/3767308.3837703}
}
```

## License

This code is released for research purposes under [CC BY-NC-ND 4.0](LICENSE).

## Acknowledgements

The authors thank the organizers of the [AADD 2026 Grand Challenge](https://iplab.dmi.unict.it/mfs/acm-aadd-challenge-2026/). External resources are subject to the terms set by their providers.
