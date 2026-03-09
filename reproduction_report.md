# Reproduction Report

## Section 1 — Summary Table

| Asset | Type | Status | Notes |
| --- | --- | --- | --- |
| pytest | test | N/A | No test suite discovered in the repository. |
| DASH_simulation.py | script | PASS | Executed in conda env py310 via patches/run_dash_simulation.py; figure saved to artifacts/figures/python/DASH_simulation_figure1.png. |
| dash_main_for_paper.py | script | PASS | Python port of Dash_main_for paper.jl and DASH_functions_for paper.jl; figures 1, 2, and 5 saved to artifacts/figures/ported_julia/. |
| Dash_main_for paper.jl + DASH_functions_for paper.jl | Julia scripts | CONVERTED | Not executed directly because the requested workflow was changed to Windows + Python; functionality was ported to dash_main_for_paper.py and dash_paper_functions.py. |
| adaptive-optics-progress-demo.ipynb | notebook | PASS | Tutorial notebook created and executed successfully in py310; executed copy saved as output/jupyter-notebook/adaptive-optics-progress-demo.executed.ipynb. |
| CLI entry points | cli | N/A | No CLI entry points discovered. |

## Section 2 — Environment Specification

- Conda environment: py310
- Python executable: C:\Users\TSingSV\anaconda3\envs\py310\python.exe
- Python version: 3.10.16 | packaged by Anaconda, Inc. | (main, Dec 11 2024, 16:19:12) [MSC v.1929 64 bit (AMD64)]
- Platform: Windows-10-10.0.26200-SP0
- OS:
  - OS Name:                       Microsoft Windows 11 专业版
  - OS Version:                    10.0.26200 N/A Build 26200
  - System Type:                   x64-based PC
  - BIOS Version:                  American Megatrends Inc. 0606, 10/28/2024
- GPU / CUDA:
```text
Mon Mar  9 11:29:01 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 560.94                 Driver Version: 560.94         CUDA Version: 12.6     |
```

### conda list
```text
# packages in environment at C:\Users\TSingSV\anaconda3\envs\py310:
#
# Name                    Version                   Build  Channel
annotated-types           0.7.0                    pypi_0    pypi
asttokens                 2.0.5              pyhd3eb1b0_0  
beautifulsoup4            4.13.4                   pypi_0    pypi
blas                      1.0                         mkl  
bleach                    6.2.0                    pypi_0    pypi
bottleneck                1.4.2           py310hc99e966_0  
brotli-python             1.0.9           py310h5da7b33_9  
bzip2                     1.0.8                h2bbff1b_6  
ca-certificates           2025.6.15            h4c7d964_0    conda-forge
cairo                     1.16.0               h85cdd14_6  
certifi                   2025.1.31                pypi_0    pypi
cffi                      1.17.1                   pypi_0    pypi
charset-normalizer        3.4.1                    pypi_0    pypi
click                     8.2.0                    pypi_0    pypi
clr-loader                0.2.7.post0              pypi_0    pypi
colorama                  0.4.6           py310haa95532_0  
coloredlogs               15.0.1                   pypi_0    pypi
comm                      0.2.1           py310haa95532_0  
contourpy                 1.3.1           py310h214f63a_0  
cycler                    0.11.0             pyhd3eb1b0_0  
dav1d                     1.2.1                h2bbff1b_0  
debugpy                   1.8.11          py310h5da7b33_0  
decorator                 4.4.2                    pypi_0    pypi
exceptiongroup            1.2.0           py310haa95532_0  
executing                 0.8.3              pyhd3eb1b0_0  
expat                     2.7.1                h8ddb27b_0  
ffmpeg                    6.1.1                hc79a5da_3  
ffmpeg-python             0.2.0                    pypi_0    pypi
filelock                  3.18.0                   pypi_0    pypi
flatbuffers               25.2.10                  pypi_0    pypi
fontconfig                2.14.1               hb33846d_3  
fonttools                 4.55.3          py310h827c3e9_0  
freetype                  2.12.1               ha860e81_0  
fsspec                    2024.6.1                 pypi_0    pypi
future                    1.0.0                    pypi_0    pypi
gdown                     5.2.0                    pypi_0    pypi
graphite2                 1.3.14               hd77b12b_1  
harfbuzz                  10.2.0               hf458a27_0  
humanfriendly             10.0                     pypi_0    pypi
icu                       73.1                 h6c2663c_0  
idna                      3.10                     pypi_0    pypi
imageio                   2.37.0                   pypi_0    pypi
imageio-ffmpeg            0.6.0                    pypi_0    pypi
imgviz                    1.7.6                    pypi_0    pypi
intel-openmp              2023.1.0         h59b6b97_46320  
ipykernel                 6.29.5          py310haa95532_1  
ipython                   8.30.0          py310haa95532_0  
ipywidgets                8.1.5           py310haa95532_0  
jedi                      0.19.2          py310haa95532_0  
jinja2                    3.1.4                    pypi_0    pypi
jpeg                      9e                   h827c3e9_3  
jupyter_client            8.6.3           py310haa95532_0  
jupyter_core              5.7.2           py310haa95532_0  
jupyterlab_widgets        3.0.13          py310haa95532_0  
kaggle                    1.7.4.2                  pypi_0    pypi
kiwisolver                1.4.8           py310h5da7b33_0  
krb5                      1.20.1               h5b6d351_0  
labelme                   5.8.1                    pypi_0    pypi
lark                      1.2.2                    pypi_0    pypi
lazy-loader               0.4                      pypi_0    pypi
lcms2                     2.16                 hb4a4139_0  
lerc                      4.0.0                h5da7b33_0  
libdeflate                1.22                 h5bf469e_0  
libffi                    3.4.4                hd77b12b_1  
libglib                   2.78.4               ha17d25a_0  
libiconv                  1.16                 h2bbff1b_3  
libogg                    1.3.5                h2bbff1b_1  
libpng                    1.6.39               h8cc25b3_0  
libpq                     17.4                 h70ee33d_0  
libsodium                 1.0.18               h62dcd97_0  
libtheora                 1.1.1                h8cc25b3_3  
libtiff                   4.5.1                h44ae7cf_1  
libwebp-base              1.3.2                h3d04722_1  
libxml2                   2.13.8               h866ff63_0  
loguru                    0.7.3                    pypi_0    pypi
lxml                      5.4.0                    pypi_0    pypi
lz4-c                     1.9.4                h2bbff1b_1  
markupsafe                2.1.5                    pypi_0    pypi
matplotlib                3.10.0          py310haa95532_0  
matplotlib-base           3.10.0          py310he19b0ae_0  
matplotlib-inline         0.1.6           py310haa95532_0  
mkl                       2023.1.0         h6b88ed4_46358  
mkl-service               2.4.0           py310h827c3e9_2  
mkl_fft                   1.3.11          py310h827c3e9_0  
mkl_random                1.2.8           py310hc64d2fc_0  
moviepy                   1.0.3                    pypi_0    pypi
mpmath                    1.3.0                    pypi_0    pypi
natsort                   8.4.0                    pypi_0    pypi
nest-asyncio              1.6.0           py310haa95532_0  
networkx                  3.4.2                    pypi_0    pypi
nptdms                    1.10.0                   pypi_0    pypi
numexpr                   2.10.1          py310h4cd664f_0  
numpy                     2.0.1           py310h055cbcc_1  
numpy-base                2.0.1           py310h65a83cf_1  
onnxruntime               1.21.1                   pypi_0    pypi
opencv-python             4.11.0.86                pypi_0    pypi
openjpeg                  2.5.2                hae555c5_0  
openssl                   3.5.0                ha4e3fda_1    conda-forge
osam                      0.2.3                    pypi_0    pypi
packaging                 24.2            py310haa95532_0  
pandas                    2.2.3           py310h5da7b33_0  
parso                     0.8.4           py310haa95532_0  
pcre2                     10.42                h0ff8eda_1  
pillow                    10.4.0                   pypi_0    pypi
pip                       25.0            py310haa95532_0  
pixman                    0.40.0               h2bbff1b_1  
platformdirs              3.10.0          py310haa95532_0  
proglog                   0.1.10                   pypi_0    pypi
prompt-toolkit            3.0.43          py310haa95532_0  
prompt_toolkit            3.0.43               hd3eb1b0_0  
protobuf                  6.30.2                   pypi_0    pypi
psutil                    5.9.0           py310h827c3e9_1  
pure_eval                 0.2.2              pyhd3eb1b0_0  
pycparser                 2.22                     pypi_0    pypi
pydantic                  2.11.3                   pypi_0    pypi
pydantic-core             2.33.1                   pypi_0    pypi
pydub                     0.25.1                   pypi_0    pypi
pygments                  2.15.1          py310haa95532_1  
pyparsing                 3.2.0           py310haa95532_0  
pyqt                      6.7.1           py310h5da7b33_0  
pyqt5                     5.15.11                  pypi_0    pypi
pyqt5-qt5                 5.15.2                   pypi_0    pypi
pyqt5-sip                 12.17.0                  pypi_0    pypi
pyqt6-sip                 13.9.1          py310h827c3e9_0  
pyreadline3               3.5.4                    pypi_0    pypi
pysocks                   1.7.1                    pypi_0    pypi
python                    3.10.16              h4607a30_1  
python-dateutil           2.9.0post0      py310haa95532_2  
python-docx               1.1.2                    pypi_0    pypi
python-dotenv             1.1.0                    pypi_0    pypi
python-slugify            8.0.4                    pypi_0    pypi
python-tzdata             2025.2             pyhd3eb1b0_0  
pythonnet                 3.0.5                    pypi_0    pypi
pytz                      2025.2                   pypi_0    pypi
pywin32                   308             py310h5da7b33_0  
pyyaml                    6.0.2                    pypi_0    pypi
pyzmq                     26.2.0          py310h5da7b33_0  
qtbase                    6.7.3                h0804d20_0  
qtdeclarative             6.7.3                h5da7b33_0  
qtsvg                     6.7.3                hf2fb9eb_0  
qttools                   6.7.3                h0de5f00_0  
qtwebchannel              6.7.3                h5da7b33_0  
qtwebsockets              6.7.3                h5da7b33_0  
requests                  2.32.3                   pypi_0    pypi
scikit-image              0.25.2                   pypi_0    pypi
scipy                     1.15.3                   pypi_0    pypi
semver                    3.0.4                    pypi_0    pypi
setuptools                75.8.0          py310haa95532_0  
sip                       6.10.0          py310h5da7b33_0  
six                       1.16.0             pyhd3eb1b0_1  
soupsieve                 2.7                      pypi_0    pypi
sqlite                    3.45.3               h2bbff1b_0  
stack_data                0.2.0              pyhd3eb1b0_0  
sympy                     1.14.0                   pypi_0    pypi
tbb                       2021.8.0             h59b6b97_0  
text-unidecode            1.3                      pypi_0    pypi
tifffile                  2025.5.10                pypi_0    pypi
tk                        8.6.14               h0416ee5_0  
tomli                     2.0.1           py310haa95532_0  
torch                     2.7.0+cu126              pypi_0    pypi
torchaudio                2.7.0+cu126              pypi_0    pypi
torchvision               0.22.0+cu126             pypi_0    pypi
tornado                   6.4.2           py310h827c3e9_0  
tqdm                      4.67.1                   pypi_0    pypi
traitlets                 5.14.3          py310haa95532_0  
typing-inspection         0.4.0                    pypi_0    pypi
typing_extensions         4.12.2          py310haa95532_0  
tzdata                    2025a                h04d1e81_0  
ucrt                      10.0.22621.0         h57928b3_1    conda-forge
unicodedata2              15.1.0          py310h827c3e9_1  
urllib3                   2.3.0                    pypi_0    pypi
vc                        14.42                haa95532_4  
vc14_runtime              14.44.35208         h818238b_26    conda-forge
vs2015_runtime            14.44.35208         h38c0c73_26    conda-forge
wcwidth                   0.2.5              pyhd3eb1b0_0  
webencodings              0.5.1                    pypi_0    pypi
websockets                15.0.1                   pypi_0    pypi
wheel                     0.45.1          py310haa95532_0  
widgetsnbextension        4.0.13          py310haa95532_0  
win32-setctime            1.2.0                    pypi_0    pypi
xz                        5.6.4                h4754444_1  
zeromq                    4.3.5                hd77b12b_0  
zlib                      1.2.13               h8cc25b3_1  
zospy                     2.1.0                    pypi_0    pypi
zstd                      1.5.6                h8880b57_0
```

## Section 3 — Patch Log

| File path | Original line | Patched line | Reason |
| --- | --- | --- | --- |
| patches/run_dash_simulation.py | N/A | Added new wrapper file | Executes the original DASH_simulation.py headlessly in py310, injects numpy as np, preserves compatibility with numpy 2.x, and saves figures without editing the source script. |
| dash_paper_functions.py | N/A | Added new Python module | Ports the logic from DASH_functions_for paper.jl to Python so the Julia simulation can run natively in the Windows Python environment. |
| dash_main_for_paper.py | N/A | Added new Python script | Ports the execution flow and user variables from Dash_main_for paper.jl to Python and writes figure outputs. |
| patches/run_windows_assets.ps1 | N/A | Added new PowerShell runner | Runs both Python entrypoints in the existing conda env py310 and captures logs under artifacts/logs. |
| output/jupyter-notebook/adaptive-optics-progress-demo.ipynb | N/A | Added new notebook | Demonstrates adaptive optics progress, irradiance checkpoints, and seeded cross-method comparisons in a runnable tutorial notebook. |

No original repository source files were modified.

## Section 4 — Data Manifest

- External downloads required: none
- Data provenance: all 40 CSV files were already bundled in the repository and were mirrored to C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\ for reporting consistency.

| File | Size (bytes) | Source URL | Local path |
| --- | ---: | --- | --- |
| source data\FIG 1\csa_100.csv | 49024 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\csa_100.csv |
| source data\FIG 1\csa_1000.csv | 50211 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\csa_1000.csv |
| source data\FIG 1\CSA_25.csv | 50205 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\CSA_25.csv |
| source data\FIG 1\csa_stdev_100.csv | 48222 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\csa_stdev_100.csv |
| source data\FIG 1\csa_stdev_1000.csv | 47665 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\csa_stdev_1000.csv |
| source data\FIG 1\csa_stdev_25.csv | 50061 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\csa_stdev_25.csv |
| source data\FIG 1\DASH_100.csv | 50170 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_100.csv |
| source data\FIG 1\DASH_1000.csv | 50084 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_1000.csv |
| source data\FIG 1\DASH_25.csv | 49781 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_25.csv |
| source data\FIG 1\DASH_stdev_100.csv | 46904 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_stdev_100.csv |
| source data\FIG 1\DASH_stdev_1000.csv | 46323 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_stdev_1000.csv |
| source data\FIG 1\DASH_stdev_25.csv | 48200 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\DASH_stdev_25.csv |
| source data\FIG 1\fsharp_100.csv | 50432 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_100.csv |
| source data\FIG 1\fsharp_1000.csv | 50176 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_1000.csv |
| source data\FIG 1\fsharp_25.csv | 49920 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_25.csv |
| source data\FIG 1\fsharp_stdev_100.csv | 47617 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_stdev_100.csv |
| source data\FIG 1\fsharp_stdev_1000.csv | 46337 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_stdev_1000.csv |
| source data\FIG 1\fsharp_stdev_25.csv | 50177 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\fsharp_stdev_25.csv |
| source data\FIG 1\ga_100.csv | 2100 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\ga_100.csv |
| source data\FIG 1\ga_1000.csv | 2527 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\ga_1000.csv |
| source data\FIG 1\GA_25.csv | 1800 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\GA_25.csv |
| source data\FIG 1\ga_stdev_100.csv | 5520 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\ga_stdev_100.csv |
| source data\FIG 1\ga_stdev_1000.csv | 5527 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\ga_stdev_1000.csv |
| source data\FIG 1\ga_stdev_25.csv | 5596 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\ga_stdev_25.csv |
| source data\FIG 1\impact_100.csv | 50432 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_100.csv |
| source data\FIG 1\impact_1000.csv | 49408 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_1000.csv |
| source data\FIG 1\impact_25.csv | 49920 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_25.csv |
| source data\FIG 1\impact_stdev_100.csv | 47361 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_stdev_100.csv |
| source data\FIG 1\impact_stdev_1000.csv | 46849 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_stdev_1000.csv |
| source data\FIG 1\impact_stdev_25.csv | 49665 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\impact_stdev_25.csv |
| source data\FIG 1\pa_100.csv | 48531 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\pa_100.csv |
| source data\FIG 1\pa_1000.csv | 49899 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\pa_1000.csv |
| source data\FIG 1\PA_25.csv | 50198 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\PA_25.csv |
| source data\FIG 1\pa_stdev_100.csv | 48228 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\pa_stdev_100.csv |
| source data\FIG 1\pa_stdev_1000.csv | 47530 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\pa_stdev_1000.csv |
| source data\FIG 1\pa_stdev_25.csv | 50105 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 1\pa_stdev_25.csv |
| source data\FIG 2\FIG_2A.csv | 7609 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 2\FIG_2A.csv |
| source data\FIG 2\FIG_2B.csv | 133176 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 2\FIG_2B.csv |
| source data\FIG 3\FIG_3C.csv | 10307 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 3\FIG_3C.csv |
| source data\FIG 4\FIG_4.csv | 1672 | bundled-in-repo | C:\Users\TSingSV\Datasets\Dynamic-Adaptive-Scattering-Compensation-Holography\source data\FIG 4\FIG_4.csv |

## Section 5 — Verdict

**FULLY REPRODUCED**

- The Windows-native workflow using the existing conda env py310 succeeded.
- The original Python demo ran successfully through a non-invasive wrapper.
- The Julia execution path was converted to Python as requested and the port ran successfully.
- No manual dataset download or model acquisition was required.
