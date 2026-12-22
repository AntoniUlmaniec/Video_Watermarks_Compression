# System do testowania odporności znaków wodnych na kompresję wideo
 
Praca inżynierska, AGH. System osadza znak wodny w nagraniu, kompresuje je z różnymi wartościami CRF,
a potem sprawdza, czy znak da się odczytać (BER) i jaka jest jakość obrazu (PSNR, VMAF).
 
```
nagranie -> znakowanie -> kompresja -> odczyt i ocena -> CSV -> wykresy i tabele
```
 
- **Metody:** DWT-DCT, StegaStamp, Video Seal
- **Kodeki:** H.264 (libx264), H.265 (libx265)
- **Nagrania:** 6 naturalnych i 14 syntetycznych
 
## Struktura
 
| Folder | Zawartość |
|---|---|
| `src/module1_watermark` | adaptery metod znakowania |
| `src/module2_compression` | kompresja przez FFmpeg |
| `src/module3_datasets` | przygotowanie i wybór nagrań |
| `src/module4_metrics` | PSNR, VMAF, BER |
| `src/module5_analysis` | wykresy i tabele |
| `results` | wyniki |
 
## Instalacja
 
Potrzebne są conda oraz FFmpeg z obsługą libx264, libx265 i libvmaf. Każda sieć neuronowa ma osobne środowisko.
 
**1. Główne (DWT-DCT, pomiary, analiza)**
 
```
conda create -n watermark python=3.13
conda activate watermark
pip install -r requirements.txt
```
 
**2. Video Seal** (Python 3.10, PyTorch 2.4.0): środowisko `videoseal`, instalacja według
[facebookresearch/videoseal](https://github.com/facebookresearch/videoseal).
 
**3. StegaStamp** (Python 3.12, TensorFlow 2.21)
 
```
conda create -n stegastamp python=3.12
conda activate stegastamp
pip install tensorflow==2.21 opencv-python
```
 
Repozytoria obu sieci muszą leżeć obok folderu projektu:
 
```
Video_Watermarks_Compression/
videoseal/
StegaStamp/saved_models/stegastamp_pretrained/
```
 
Na koniec w `main.py` trzeba ustawić własne ścieżki do `python.exe` w obu środowiskach (lista `METHODS`).
 
### Wagi StegaStamp
 
Kopia z https://github.com/ytfrdfiw/StegaStamp. Wagi są tam w częściach (`.zip.001`, `.002`, `.003`),
które trzeba rozpakować, np. programem 7-Zip. Sumy kontrolne SHA-256:
 
- `saved_model.pb`: 42c4be663021a1d98f82eed425ac6643aa149d57e8bb5a60be2247e19937f095
- `variables.data-00000-of-00001`: 1ca5cd940906f57454fcf3d05d4f81edd87066903f7ced2ba57399614bca3bf0
- `variables.index`: 8c038f8fa37dba430c59dd91a654f2aedffff27acf0efed657d2d15f46d5149c
 
## Uruchomienie
 
Pliki `.yuv` z Netflix Open Content należy umieścić w `data/01_raw`, a potem w środowisku głównym:
 
```
python src/module3_datasets/prepare_yuv.py
python src/module3_datasets/synthetic_gen.py
python main.py
python analyze.py
```
 
`main.py` zapisuje wyniki do `results/experiment_logs.csv` i nadpisuje poprzednie.
`analyze.py` korzysta także z plików w `data/05_extracted`, dlatego uruchamia się go po `main.py`.
 
Wybór nagrań: `siti.py` i `siti_selection.py` (SI i TI) oraz `vca_complexity.py` i `vca_plot.py` (E i h).
Skrypt `vca_complexity.py` wymaga programu [VCA](https://github.com/cd-athena/VCA) w `tools/vca.exe`.
 
## Rozbudowa
 
- **Nowa metoda:** adapter z poleceniami `embed` i `extract` oraz wpis na liście `METHODS` w `main.py`
- **Nowy kodek lub CRF:** wpis w słowniku `CODECS` w `main.py`
- **Nowe nagranie:** plik `.mp4` w `data/01_raw` lub `data/02_synthetic`
 
## Autor
 
Antoni Ulmaniec
 
