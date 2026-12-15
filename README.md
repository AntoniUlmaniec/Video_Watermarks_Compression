# System do testowania odporności znaków wodnych na kompresję wideo

Praca inżynierska (AGH). System osadza znak wodny w nagraniu, kompresuje je kodekiem H.264 lub H.265
z różnymi wartościami CRF, a potem sprawdza, czy znak da się odczytać (BER) i jak wygląda film (PSNR, VMAF).

## Wagi StegaStamp

Kopia z https://github.com/ytfrdfiw/StegaStamp (`saved_models/stegastamp_pretrained`).
Sumy kontrolne SHA-256:

- `saved_model.pb`: 42c4be663021a1d98f82eed425ac6643aa149d57e8bb5a60be2247e19937f095
- `variables.data-00000-of-00001`: 1ca5cd940906f57454fcf3d05d4f81edd87066903f7ced2ba57399614bca3bf0
- `variables.index`: 8c038f8fa37dba430c59dd91a654f2aedffff27acf0efed657d2d15f46d5149c
