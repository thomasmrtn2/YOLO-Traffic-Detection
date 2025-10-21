# 🚁 YOLOv11m — Drone Object Detection (VisDrone Dataset)

## 📖 Overview
This project focuses on **aerial object detection** using **YOLOv11m** on the **VisDrone2019-DET** dataset.  
The objective was to detect and classify common road and urban objects (e.g., **person, car, bus, truck**)  
from drone footage, a challenging scenario due to scale variation, occlusion, and camera motion.

This notebook walks through the entire workflow — from dataset preparation to model evaluation and video inference —  
with a goal of achieving a robust, generalizable detector for real-world aerial scenes.

---

## 🧩 Dataset Preparation
We used the **VisDrone2019-DET** dataset, which provides thousands of annotated drone images across urban environments.  
Since the original dataset uses a **non-YOLO annotation format**, we implemented two custom preprocessing scripts located in the `src/` directory:

- `download_and_convert_visdrone.py` → Automatically downloads the official VisDrone dataset and converts bounding box annotations to YOLO format (`images/` + `labels/`).
- `remap_classes.py` → Simplifies the original 10+ category IDs into a **6-class structure**:
*person, bicycle, motorcycle, car, truck, bus*


After conversion, the dataset was reorganized as follows:
```bash
data/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
  ├── train/
  ├── val/
  └── test/
```

These scripts were written based on:
- The official **Ultralytics YOLO utilities** for dataset conversion (adapted for VisDrone),
- The **VisDrone2019-DET official annotation specifications**,
- And project-specific needs (custom class remapping, dataset reorganization).


## ⚙️ Model Training
Training was conducted using **YOLOv11m** with the Ultralytics framework.
Two configurations were compared:

- Model A → Trained with the **original VisDrone 10-class taxonomy**
- Model B → Trained with a **simplified 6-class taxonomy**

Training parameters (Model B):
- epochs: 100
- imgsz: 960
- batch: 16
- optimizer: AdamW
- lr0: 0.003
- momentum: 0.9
- weight_decay: 0.0005
- warmup_epochs: 3
- patience: 15
- device: 0

Configuration YAMLs are stored in the `args/` folder, and final model weights are available in the `weights/`directory.

## 📊 Results

| Metric | Value |
|--------:|-------:|
| **F1 Score** | 0.563 |
| **Precision** | 0.657 |
| **Recall** | 0.492 |
| **mAP50** | 0.583 |
| **mAP50-95** | 0.382 |

The best-performing configuration was obtained with **conf = 0.30** and **iou = 0.50**.  
These results show that the simplified 6-class YOLOv11m model performs consistently well on medium and large objects (cars, trucks, buses), achieving a solid trade-off between precision and recall.

However, **small or distant targets** (persons, motorcycles) remain challenging to detect,mainly due to the limited input resolution (960 px) and VRAM constraints during training.  
A higher image size would likely improve recall and localization precision on such classes.

**Confusion matrices** and metric evolution plots (Precision, Recall, mAP curves) for both *Model A* and *Model B* are available in the `results/` folder.

<p align="center">
  <img src="results/curves/metrics_Model_B.png" width="1100">
</p>

## 🎥 Demo

To visually evaluate the model’s performance, we tested the final YOLOv11m model on both **static images** from the test set and a **real drone video**.

### 🖼️ Image Inference
The model was evaluated on several test images using the final weights (`best_Model_B.pt`) and optimal parameters (**conf = 0.30**, **iou = 0.50**).

Results show accurate detections of cars, trucks, and buses, while smaller objects like persons or motorcycles are occasionally missed due to their small scale and partial occlusions.

<p align="center">
  <img src="results/images/image_1_annotated.png" width="800">
  <img src="results/images/image_2_annotated.png" width="800">
</p>

> The model maintains consistent detection accuracy across varied drone viewpoints and lighting conditions.

---

### 🎬 Video Inference
The model was also applied to a **30-second aerial video** showing highway traffic, downloaded from [Mixkit](https://mixkit.co/free-stock-video/highway-traffic-seen-through-drone-1244/) and licensed under the *Mixkit Stock Video Free License*.

The video demonstrates the model’s stability across consecutive frames:  
bounding boxes remain steady, and detections adapt well to object motion. There still some confusion sometimes between the classes *truck* and *bus*

<video src="results/video/highway_demo_output.mp4" controls width="720">
  Your browser does not support the video tag.
</video>

> Annotated video available at:  
> `results/video/highway_demo_output.mp4`

---

**Key observation:**  
The YOLOv11m model generalizes effectively to unseen aerial sequences, showing strong spatial precision and temporal consistency even in complex, dynamic scenes.


## 🧠 Repository Structure

The repository is organized to keep all assets, scripts, and results well separated and reproducible.

```bash
.
├── args/               # YAML configuration files used for training experiments
│   ├── args_Model_A.yaml
│   └── args_Model_B.yaml
│
├── data/               # Dataset folder (VisDrone images & YOLO labels)
│   ├── demo_images/
│   └── demo_videos/
│
├── notebooks/          # Main notebook with the complete YOLO training pipeline
│   └── YOLO_VisDrone_Detection.ipynb
│
├── results/            # Evaluation outputs and visual results
│   ├── curves/         # Training and evaluation metric curves
│   ├── images/         # Annotated test images
│   └── video/          # Annotated video demo(s)
│
├── src/                # Custom Python scripts for dataset preparation
│   ├── download_and_convert_visdrone.py
│   └── remap_classes.py
│
├── weights/            # Trained YOLOv11m model weights (.pt files)
│   ├── best_Model_A.pt
│   └── best_Model_B.pt
│
├── environment.yml     # Conda environment definition
└── README.md           # Project documentation (this file)
```

Each folder serves a specific purpose:
- `src/` → preprocessing and dataset preparation scripts.
- `args/` → stores experiment configurations for full reproducibility.
- `weights/` → trained YOLO checkpoints for both model variants.
- `results/` → includes all evaluation artifacts (plots, metrics, annotated visuals).
- `notebooks/` → contains the main end-to-end training and evaluation notebook.


## 🧰 Environment Setup

All experiments were performed in a dedicated **Conda environment (`dl_env`)**  
to ensure reproducibility and dependency isolation.

### 🔧 Option 1 — Create environment manually
```bash
conda create -n dl_env python=3.10
conda activate dl_env
pip install ultralytics tqdm pillow opencv-python matplotlib seaborn
```

### 🔧 Option 2 — Use the provided environment file
The repository includes an `environment.yml` file that defines all dependencies required for the project.

```bash
conda env create -f environment.yml
conda activate dl_env
```

🧠 Main Dependencies

| Library	| Purpose |
|-------:|-------:|
| ultralytics	|YOLOv11m training, evaluation and inference |
| opencv-python	| Image & video processing| 
| tqdm	| Progress bars for dataset conversion|
| pillow (PIL)	| Image manipulation during preprocessing |
| matplotlib / seaborn	| Visualization of metrics and results |
| pandas / numpy | Data manipulation and result analysis | 


💡 Tip:
If you plan to re-train the model from scratch, ensure your GPU drivers and CUDA toolkit are properly configured.
You can verify PyTorch GPU availability with:
```bash
import torch
print(torch.cuda.is_available(), torch.cuda.get_device_name(0))
```


## 🏁 Reproduction Steps

This section provides the full step-by-step workflow to reproduce the project results,  
from dataset preparation to final video inference.

### 1️⃣ Dataset Download & Conversion
Use the preprocessing scripts located in the `src/` folder to automatically download  
and convert the VisDrone2019-DET dataset into YOLO format.

```bash
python src/download_and_convert_visdrone.py
python src/remap_classes.py
```

This will create the following structure:
```bash
data/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

### 2️⃣ Model Training

Train the YOLOv11m model on the preprocessed dataset using the provided configuration files.
```bash
yolo detect train model=yolo11m.pt data=data.yaml epochs=100 imgsz=960 batch=16 device=0 optimizer=AdamW lr0=0.003 lrf=0.05 weight_decay=0.0005
```

Training arguments are stored in the `args/` folder (args_Model_A.yaml for the original taxonomy, args_Model_B.yaml for the simplified one).


### 3️⃣ Model Evaluation

Evaluate your best model on the test set using YOLO’s validation command.
```bash
yolo detect val model=weights/best_Model_B.pt data=data.yaml
```

The evaluation automatically computes:
- **Precision** / **Recall** / **F1-score**
- **mAP@0.5** and **mAP@0.5:0.95**
- **Confusion matrices** (normalized and raw)

Results are saved in:
`results/runs/detect/val/`

### 4️⃣ Inference on Images or Video

Run inference on custom images or Video from the test set or new aerial scenes.
Please refer to the notebooks `notebooks\YOLO-Vis_Drone_Detection.ipynb` for the correct scripts.


## 🧠 Key Takeaways

- The **simplified 6-class version** of YOLOv11m provided a better trade-off between precision and recall  
  than the original 10-class taxonomy, leading to faster convergence and improved generalization.  

- The model achieved **strong performance on large and medium objects** (cars, trucks, buses),  
  but smaller objects (pedestrians, motorcycles) remain challenging due to scale and partial occlusion.  

- **GPU memory limitations (VRAM)** restricted training to an input size of 960×960,  
  which likely constrained small-object detection performance.  
  With a higher-resolution input or a larger GPU, recall could further improve.  

- The final model demonstrated **robust spatial precision and temporal stability**  
  when tested on real drone footage, confirming its practical potential for aerial surveillance and traffic monitoring tasks.  

- The project pipeline — from data conversion to video inference — is **fully automated and reproducible**,  
  showing a clear end-to-end mastery of the YOLO workflow and real-world deployment considerations.


## 🙌 Credits & References

This project was developed as part of a self-directed deep learning portfolio  
focused on computer vision and real-world object detection.

### 📚 Main References
- **Ultralytics YOLOv8/YOLOv11 Documentation** — official YOLO implementation and training framework.  
  🔗 https://docs.ultralytics.com  

- **VisDrone2019-DET Dataset** — official dataset for object detection in aerial imagery.  
  🔗 https://github.com/VisDrone/VisDrone-Dataset  

- **Mixkit Free Video Dataset** — source of the drone footage used for inference demo.  
  🔗 https://mixkit.co/free-stock-video/highway-traffic-seen-through-drone-1244/  

### 🧠 Inspiration & Acknowledgements
- The preprocessing scripts in `src/` were **adapted from official Ultralytics examples**  
  and modified to fit the VisDrone dataset structure and custom class remapping.  
- All training, evaluation, and visualization pipelines were **implemented and documented manually**,  
  reflecting a full understanding of YOLO’s training, evaluation, and deployment processes.  
- Special thanks to the open-source community for providing tools and resources  
  that make modern computer vision research accessible and reproducible.

---

> © 2025 Thomas Martin — All rights reserved.  
> This project is intended for educational and research purposes.
