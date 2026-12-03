# OpenMontage Cloud Workflow

This directory provides a reproducible cloud setup for the repository's existing zero-key Remotion demo path.
It does not replace OpenMontage, modify production source behavior, or execute paid generation calls.

## Recommended route

1. GitHub Actions is the simplest deterministic setup and artifact export route.
2. Kaggle Notebooks are the best practical option for a long manual session and downloadable artifacts.
3. Colab is a fallback because sessions are limited and environment assumptions vary.

GitHub Actions is suitable for a 15–30 second zero-key test. It is not a permanent media-production queue for 5–10 minute renders.

## Secrets

Never place API keys in notebooks, shell scripts, source files, or logs.
For Kaggle or Colab, add keys only through the platform's secret UI and read them into environment variables.
For GitHub Actions, use repository or environment secrets and add a manual approval environment before production stages.

## Setup

```bash
bash cloud/setup-cloud-render.sh
```

This installs Ubuntu FFmpeg and Node/npm dependencies needed by Remotion. It does not install Piper or GPU model packages.

## 15–30 second test

```bash
bash cloud/render-test.sh
```

The script renders `animated-reel-20s.json`, verifies the MP4 exists, runs ffprobe, and prints a checksum.

## Approval gate

Before generation or final rendering:

1. Run preflight and review the provider menu.
2. Confirm the test uses no paid provider.
3. Approve the 1080p resolution and target duration.
4. Approve each asset/music/narration source.
5. Start the final render.

For 5–10 minute productions, use checkpoints and export `projects/<project-id>/` after each stage. Do not submit a single unbounded cloud job.

## Artifact export

GitHub Actions: upload `projects/demos/renders/` and `projects/<project-id>/` as workflow artifacts.
Kaggle: use Kaggle output directories and notebook download controls.
Colab: copy artifacts to Google Drive or provide a direct browser download.

No workflow here claims to have executed a cloud provider. Cloud credentials and account sessions must be supplied externally.
