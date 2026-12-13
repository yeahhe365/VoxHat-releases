# NOTICE

## What this repository is

**VoxHat-releases** is the distribution repository for **VoxHat**. Installer
downloads are temporarily paused, and this repository currently has no public
releases. When distribution resumes, official macOS installers (DMG) will be
published as GitHub Release assets. It is a **distribution** repository, not an
application source tree.

The public Sparkle feed is published from the main VoxHat repository to this
repository's `gh-pages` branch:
<https://yeahhe365.github.io/VoxHat-releases/appcast.xml>.

- Product site: https://voxhat.com/
- User handbook: https://voxhat.com/docs/
- Support: https://voxhat.com/docs/support/contact/

## License history

- **Current product** (VoxHat 0.9+): Proprietary commercial software — see [LICENSE](LICENSE).
- **Historical snapshots** published under MIT remain available under MIT for those specific commits only. New contributions, official installers, and commercial builds are not MIT. Historical snapshots live in the main source repository.

## License

VoxHat is **proprietary commercial software**. See [LICENSE](LICENSE).

Downloading or installing a binary does **not** grant rights beyond the product
license, trial/Free/Pro entitlements, and the privacy / terms summaries in the
user handbook.

## Third-party components

VoxHat uses the following open-source components, including optional runtimes and separately downloaded models:

| Component | License | Source | Usage |
|-----------|---------|--------|-------|
| [Sparkle 2](https://github.com/sparkle-project/Sparkle) | MIT | Copyright (c) Sparkle Project contributors | In-app automatic updates (`Sparkle.framework` is embedded in the shipped `.app`) |
| [WebRTC](https://github.com/stasel/WebRTC/tree/154.0.0) | BSD-3-Clause and bundled component licenses | Copyright (c) 2011, The WebRTC project authors; component authors as credited in `webrtc.txt` | Pinned 154.0.0 macOS framework for encrypted phone microphone DataChannel transport. Full framework dependency notices and source revisions accompany the app. |
| [SwiftMath](https://github.com/mgriebling/SwiftMath) | MIT | Copyright (c) 2023 Computer Inspirations; iosMath copyright (c) 2013 MathChat | Native LaTeX math rendering in answers. Bundled fonts retain their GUST / OFL notices in `SwiftMath-fonts.txt` and the font resource bundle. |
| [Lucide](https://lucide.dev/icons/share-2) | ISC | Copyright (c) 2026 Lucide Icons and Contributors | Share 2 icon for the custom OpenAI-compatible provider |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Apache-2.0 | Copyright (c) sherpa-onnx authors | On-device speech recognition, loaded at runtime via `dlopen`; the C API header is vendored in the main source repository at `Sources/SherpaBridge/c-api.h` |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) | MIT | Copyright (c) Microsoft Corporation and contributors | Inference engine included in the shared sherpa runtime; the optional FireRedPunc bridge uses its C API |
| [whisper.cpp](https://github.com/ggerganov/whisper.cpp) / GGML | MIT | Copyright (c) Georgi Gerganov and contributors | On-device speech recognition engine compiled into the app; sources vendored in the main source repository at `Sources/WhisperBridge/` |
| [Silero VAD](https://github.com/snakers4/silero-vad) | MIT | Copyright (c) Silero Team | Voice activity detection ONNX model embedded at `Sources/VoxHat/Resources/silero_vad.onnx` in the main source repository |
| [GTCRN](https://github.com/Xiaobin-Rong/gtcrn) | MIT | GTCRN authors — see the full license | Denoising ONNX model embedded at `Sources/VoxHat/Resources/gtcrn_simple.onnx` in the main source repository |
| [OpenMOSS](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) | Apache-2.0 | Copyright (c) OpenMOSS authors | Optional MOSS-Transcribe-Diarize speech model downloaded by the user |
| [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp) | MIT | Copyright (c) 2026 The transcribe.cpp authors | Bundled MOSS and Cohere inference runtime (`libtranscribe.dylib`) accessed through `Sources/MossBridge/` in the main source repository |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | Copyright (c) 2023-2026 The ggml authors | Optional local LLM runtime (`llama-server`) |

Full component licenses, Sparkle's bundled dependency notices, this NOTICE, and the product LICENSE are included in `VoxHat.app/Contents/Resources/Licenses/`. Generated runtime notices are included there too. Checked-in source copies are kept in the main source repository under `third_party_licenses/` and must accompany redistribution of the app.

## Optional downloaded model notices

Model weights are downloaded separately, except for the bundled Silero VAD and GTCRN denoising models. Runtime licenses do not replace model-weight licenses.

- **Qwen4-35B-A3B**, Apache 2.0. Original model by the Qwen team at Alibaba, <https://huggingface.co/Qwen/Qwen4-35B-A3B>. The optional Q4_K_M weights use the [ggml-org GGUF conversion](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95).

- **Sharp-Spark-X2.6-4B**, Apache 2.0. Dynamic-imatrix GGUF quant of XHToken's Spark-X2.6-4B by peculiar-ragdoll, pinned to revision `d6b3e40d5f6372d16f83320230f9b26796ee956e`: <https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF/tree/d6b3e40d5f6372d16f83320230f9b26796ee956e>. The optional Q4_K_XL weights are downloaded separately and validated against SHA-256 `7785d531fa69408496d929f85fdb06f858c2417c1a7b2ba7cf0a22fafc182240` before installation.

- **SenseVoiceSmall — Powered by FunASR / FunAudioLLM (Alibaba Group).** Original model: <https://huggingface.co/FunAudioLLM/SenseVoiceSmall>. ONNX conversion: <https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-2024-07-17>. Use in VoxHat, including commercial use, is approved by the project owner (2026-10-17). Retain the source, authors and SenseVoiceSmall model name, and include the FunASR Model Open Source License Agreement v1.1 (`FunASR-Model-License.txt`).
- **Fun-ASR-Nano-2512 — FunAudioLLM / Tongyi Lab (Alibaba Group), Apache 2.0.** Original model: <https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512>. ONNX/int8 conversion by Wasser1462 / zengshuishui: <https://modelscope.cn/models/zengshuishui/FunASR-nano-onnx>; archive distributed by k2-fsa. VoxHat uses those converted weights and the original Qwen3-0.6B tokenizer without further weight changes. The actual files are traced to the Apache-2.0 conversion release and restored for this app release; exact hashes and commits are recorded in the main source repository. Full attribution and license: `Fun-ASR-Nano-Apache-2.0.txt`. Demonstration recordings in the upstream archive are outside this runtime-model notice and are not bundled with VoxHat.
- **Cohere Transcribe 2 and Transcribe 2 Nano**, Apache 2.0. Original models by Cohere and Cohere Labs: [2B](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) and [Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano). The optional Q8_0 weights are [2B](https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf) and [Nano](https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf) conversions by handy-computer. Full license: `Cohere-Transcribe-2-Apache-2.0.txt`.
- **NVIDIA Parakeet TDT 0.6B v3**, CC BY 4.0: <https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3>. The sherpa-onnx download is an ONNX/int8 conversion distributed by k2-fsa; VoxHat does not train or modify those weights. Full license: `Parakeet-CC-BY-4.0.txt`.
- **FireRedPunc Q8**: <https://huggingface.co/jiangzhuo9357/fireredpunc-onnx/tree/21ae0448b33874552d0c69dfcb0f1db45edf3f79>, an 8-bit ONNX conversion of FireRedTeam's FireRedPunc punctuation model. The pinned model repository carries the upstream Apache-2.0 license; full text: `FireRedPunc-Apache-2.0.txt`.
- Other optional weights retain their original names and source attribution: **Qwen3-ASR** by Qwen; **Spark-X2.6** by XHToken; **FireRedASR** by FireRedTeam; **Whisper** by OpenAI and **Distil-Whisper** by Hugging Face. Their upstream licenses and the limits of the conversion-artifact review are recorded in the main source repository.

## Third-party services (BYOK)

Users may configure their own API keys for:

| Category | Examples |
|----------|----------|
| Speech (ASR) | 豆包 / Volcengine, 小米 MiMo, 千问 AI 平台, 腾讯混元 ASR, Gemini, OpenAI Speech, OpenAI-compatible endpoints, Groq, ElevenLabs Scribe, Soniox, NVIDIA Speech NIM, Microsoft Azure Speech |
| Intent LLM | NVIDIA NIM, OpenAI, Anthropic, DeepSeek, Qwen, Kimi, GLM, MiniMax, Xiaomi MiMo, Grok, Gemini, Volcengine Ark (火山方舟), OpenRouter, custom OpenAI-compatible |

Audio and text may be sent to the selected provider when using cloud recognition or LLM features. Keys are stored in the macOS Keychain under the app's bundle service identity. Those services have their own terms and API usage costs.

Fresh installations use real recording; the current settings have no Demo switch. Legacy or test Demo configurations may skip microphone capture and ASR, but enabled cloud LLM features can still receive demo text and configured context. Demo is not a network privacy control.

Local Only Mode restricts public-network ASR / LLM endpoints and pauses automatic updates. It does not block license requests or manually initiated model downloads. Apple Speech behavior and resource downloads depend on the system, language, and engine; it must not be described as guaranteeing zero network access.

## License service

First Pro activation and key changes require an online check. Successful verification returns a server-signed, device-bound receipt. Current V2 receipts do not expire. License requests send the license key, device identifier and, for activation, Mac name, platform, and app version to the VoxHat license service. They do not send ASR / LLM keys, audio, or transcripts. See the [privacy policy](https://voxhat.com/docs/privacy/policy/) and [license guide](https://voxhat.com/docs/support/license/).

## Brand marks

Provider logos used in the app settings are for identification. Trademarks belong to their respective owners. VoxHat is not affiliated with or endorsed by those providers unless stated otherwise.

The Qwen AI Platform icon is derived from the [official documentation header](https://platform.qianwenai.com/docs/).
The OpenAI Blossom variants are from [OpenAI's official logo package](https://openai.com/brand/), the Kimi variants are from [Kimi's brand guidelines](https://moonshotai.github.io/Branding-Guide/), the Distil-Whisper entry uses a [Hugging Face brand asset](https://huggingface.co/brand), and the Tencent Hunyuan ASR entry uses the Hunyuan mark served by the [official Tencent Hunyuan site](https://hunyuan.tencent.com/) (`https://cdn-front.hy.tencent.com/logo.svg`).

## macOS system permissions

The app may require:

- **Microphone** — capture speech for voice typing and voice commands
- **Accessibility** — global hotkeys, caret text insertion, and `CGEvent` shortcut injection
- **Speech Recognition** — on-device speech recognition via Apple Speech
- **Local Network** — receive microphone audio from an approved companion phone over LAN
- **Automation / Apple Events** (optional) — limited control of other apps
- **Reminders / Calendar** (optional) — create to-do items and calendar events via voice commands

See the [privacy policy](https://voxhat.com/docs/privacy/policy/) and [local-only mode](https://voxhat.com/docs/privacy/local-only/).
