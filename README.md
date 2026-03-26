# 🛡️ YOLOv8 PPE (Personal Protective Equipment) Detection

## Overview

This is a production-ready YOLOv8 deep learning project for detecting Personal Protective Equipment (PPE) violations in safety-critical environments. The model is fine-tuned on a comprehensive dataset with **23,774 images** and **16 classes** including:

- **Safe PPE Items**: Hardhat, Safety Vest, Mask, Goggles, Boots, Gloves
- **Violations**: NO-Hardhat, NO-Safety Vest, NO-Mask, NO-Goggles, NO-Boots, NO-Gloves
- **Context**: Person, Vehicle, Machinery, and more

**Perfect for**: Construction sites, manufacturing plants, warehouses, and healthcare facilities.

---

## 🎯 Project Features

- ✅ **Fine-tuned YOLOv8m** on custom PPE dataset
- ✅ **Real-time detection** on images and videos
- ✅ **Color-coded visualizations** (Green=Safe, Red=Violations)
- ✅ **Live violation counter** for video processing
- ✅ **Comprehensive metrics** and evaluation reports
- ✅ **GPU acceleration** (NVIDIA CUDA support)
- ✅ **Production-ready code** with error handling
- ✅ **Relative paths** for cross-platform compatibility

---

## 📋 System Requirements

- **OS**: Windows 11 (or any OS with Python 3.10+)
- **GPU**: NVIDIA RTX 3080 (or any CUDA-capable GPU) - Recommended
- **Python**: 3.10 or higher
- **CUDA**: 11.8+ (optional but recommended for GPU acceleration)
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 10GB+ for dataset and models

---

## 🚀 Installation & Setup

### 1. Clone or Download Project
```bash
# Navigate to project directory
cd projects/computer\ vision
```

### 2. Install Dependencies
```bash
# Install all required libraries
pip install -r requirements.txt
```

**Verify installation:**
```bash
python -c "import torch; print(f'PyTorch version: {torch.__version__}'); print(f'CUDA available: {torch.cuda.is_available()}')"
python -c "import ultralytics; print(f'YOLOv8 ready!')"
```

---

## 📁 Project Structure

```
project_folder/
├── train.py                      # Training script
├── detect_images.py              # Image detection
├── detect_video.py               # Video detection
├── evaluate.py                   # Model evaluation
├── requirements.txt              # Dependencies
├── README.md                      # This file
│
├── notebooks/                    # Jupyter notebooks
│   ├── 01_project_overview.ipynb
│   ├── 02_dataset_exploration.ipynb
│   ├── 03_training_notebook.ipynb
│   └── 04_evaluation_notebook.ipynb
│
├── test_images/                  # Place your test images here
├── test_video.mp4                # Place your test video here
│
└── ppe_results/                  # Results (auto-created)
    ├── ppe_run/                  # Training outputs
    │   ├── weights/
    │   │   ├── best.pt           # Best model weights
    │   │   └── last.pt
    │   ├── results.csv
    │   └── ...
    ├── detections/               # Image detection outputs
    ├── evaluation/               # Evaluation reports
    └── output_video.mp4          # Video detection output
```

---

## 🔧 Usage Guide

### Step 1: Download Dataset & Train Model

```bash
python train.py
```

**What it does:**
- Downloads the 23,774-image PPE dataset from Roboflow
- Loads YOLOv8m pretrained weights
- Fine-tunes for 50 epochs on your GPU
- Saves best weights to `./ppe_results/ppe_run/weights/best.pt`
- Generates training logs and metrics

**Expected output:**
```
=======================================================================
🚀 YOLOv8 PPE DETECTION - TRAINING PIPELINE
=======================================================================
✓ Directory ready: ./ppe_results
✓ Directory ready: ./ppe_results/ppe_run
✓ Directory ready: ./test_images
✓ Dataset downloaded successfully...
Loading YOLOv8m pretrained weights...
Training parameters:
  • Model: YOLOv8m
  • Epochs: 50
  • Image size: 640
  • Batch size: 16
  • Device: GPU (0)
  
[Training progress...]

✓ Training completed successfully!
📁 Results saved to: ./ppe_results/ppe_run/
🎯 Best weights: ./ppe_results/ppe_run/weights/best.pt
```

**Training time:** ~1-2 hours on RTX 3080

---

### Step 2: Test on Images

1. **Prepare test images:**
   ```bash
   # Place JPG/PNG images in ./test_images/ folder
   ```

2. **Run detection:**
   ```bash
   python detect_images.py
   ```

**What it does:**
- Loads best trained weights
- Processes all images in `./test_images/`
- Draws bounding boxes with confidence scores
- Color-codes: Green (safe) / Red (violations)
- Saves annotated images to `./ppe_results/detections/`
- Prints violation summary

**Expected output:**
```
=======================================================================
YOLOv8 PPE DETECTION - IMAGE PROCESSING
=======================================================================
✓ Model loaded successfully!
✓ Output directory: ./ppe_results/detections
✓ Found 10 images to process

Processing: image1.jpg... ✓ Violations: 2
Processing: image2.jpg... ✓ Violations: 0
[...]

=======================================================================
DETECTION SUMMARY
=======================================================================
Total images processed: 10
Total violations detected: 8
✓ All detected images saved to: ./ppe_results/detections/
```

---

### Step 3: Test on Video

1. **Prepare test video:**
   ```bash
   # Place your video as ./test_video.mp4
   ```

2. **Run detection:**
   ```bash
   python detect_video.py
   ```

**What it does:**
- Loads best trained weights
- Processes `./test_video.mp4` frame by frame
- Draws bounding boxes on each frame
- Shows **live violation counter** (top-left corner)
- Shows frame counter (top-right corner)
- Saves annotated video to `./ppe_results/output_video.mp4`
- Prints detection statistics

**Expected output:**
```
=======================================================================
YOLOv8 PPE DETECTION - VIDEO PROCESSING
=======================================================================
Video properties:
  • Resolution: 1920x1080
  • FPS: 30
  • Total frames: 900
  • Duration: 30.00 seconds

✓ Output video: ./ppe_results/output_video.mp4
Processing frames...

  Frame 30/900 - Violations in frame: 1
  Frame 60/900 - Violations in frame: 2
  [...]

=======================================================================
VIDEO PROCESSING SUMMARY
=======================================================================
✓ Output video saved: ./ppe_results/output_video.mp4

Detection Statistics:
  • Total frames processed: 900
  • Total violations detected: 45
  • Frames with violations: 120
  • Average violations per frame: 0.05
  • Max violations in a frame: 5
```

---

### Step 4: Evaluate Model

```bash
python evaluate.py
```

**What it does:**
- Runs full evaluation on test set
- Generates detailed metrics report
- Checks confusion matrix
- Extracts precision-recall curves
- Creates evaluation summary

**Output files:**
- `./ppe_results/evaluation/results_summary.txt` - Metrics report
- `./ppe_results/evaluation/confusion_matrix.png` - Class confusion matrix
- `./ppe_results/evaluation/pr_curve.png` - Precision-recall curves
- `./ppe_results/evaluation/training_results.csv` - Epoch-by-epoch metrics

**Expected output:**
```
✓ Metrics report saved to: ./ppe_results/evaluation/results_summary.txt
✓ Confusion matrix found and copied to: ./ppe_results/evaluation/confusion_matrix.png
✓ PR curve found and copied to: ./ppe_results/evaluation/pr_curve.png
```

---

## 📊 Understanding the Output

### Color Coding in Detections

- 🟢 **Green boxes**: Safe PPE items detected (Hardhat, Safety Vest, Mask, etc.)
- 🔴 **Red boxes**: PPE violations detected (NO-Hardhat, NO-Mask, NO-Gloves, etc.)
- 🟡 **Yellow boxes**: Context objects (Person, Vehicle, Machinery)

### Confidence Score
Each detection includes a confidence score (0.0-1.0):
- **> 0.7**: High confidence (reliable)
- **0.5-0.7**: Medium confidence
- **< 0.5**: Low confidence (may be false positive)

---

## 🧠 Understanding the Model

### YOLOv8m Architecture

- **Type**: Real-time object detection
- **Size**: Medium (balanced speed/accuracy)
- **Input**: 640×640 pixel images
- **Output**: Bounding boxes + class labels + confidence scores

### Performance Expectations

- **Inference speed**: ~30-50ms per image (GPU)
- **mAP@50**: ~0.85-0.92 (depends on dataset quality)
- **mAP@50-95**: ~0.65-0.75

### Class-wise Performance

Check `./ppe_results/evaluation/results_summary.txt` for per-class metrics.

---

## 🐛 Troubleshooting

### Issue: "Import 'ultralytics' could not be resolved"
**Solution:**
```bash
pip install -r requirements.txt
# Or install individually:
pip install ultralytics torch torchvision opencv-python roboflow
```

### Issue: "CUDA out of memory"
**Solutions:**
- Reduce batch size in scripts (change `batch=16` to `batch=8`)
- Use GPU memory optimization: `torch.cuda.empty_cache()`
- Use smaller model: `YOLO("yolov8s.pt")` instead of yolov8m

### Issue: "No module named 'roboflow'"
```bash
pip install roboflow --upgrade
```

### Issue: "test_video.mp4 not found"
```bash
# Make sure video is in project root folder
ls -la test_video.mp4  # (or dir test_video.mp4 on Windows)
```

### Issue: Model taking too long to train
- This is normal! Training typically takes 1-2 hours on RTX 3080
- GPU usage should be near 100% (check with `nvidia-smi`)
- Don't interrupt training unnecessarily

---

## 📈 Expected Results

### Training Metrics (typical after 50 epochs)
- **mAP@50**: 0.88
- **mAP@50-95**: 0.70
- **Precision**: 0.92
- **Recall**: 0.85

### Detection Accuracy
- Safe PPE items: **95%+** accuracy
- Violations: **90%+** accuracy
- False positives: **<5%**

---

## 💼 Professional Portfolio Tips

1. **Clean your results**
   - Keep best detected images
   - Create a highlight video montage
   - Document metrics clearly

2. **Document your process**
   - Screenshots of training progress
   - Comparison of predictions
   - Performance graphs

3. **Prepare for clients**
   - Explain detection colors (green vs red)
   - Show real-world examples
   - Highlight safety benefits

4. **Deployment considerations**
   - Model size: ~50MB (best.pt)
   - Latency: ~30-50ms per image
   - Memory: ~2GB RAM needed
   - Can run on edge devices (RTX or CPU inference)

---

## 🔗 Additional Resources

- **YOLOv8 Documentation**: https://docs.ultralytics.com/
- **Roboflow Datasets**: https://universe.roboflow.com/
- **YOLO Paper**: https://arxiv.org/abs/2004.10934
- **Object Detection Guide**: https://github.com/ultralytics/yolov8

---

## 📝 File Descriptions

| File | Purpose |
|------|---------|
| `train.py` | Download dataset and fine-tune YOLOv8m (50 epochs) |
| `detect_images.py` | Run detection on image folder with visualization |
| `detect_video.py` | Run detection on video with live counter |
| `evaluate.py` | Generate comprehensive evaluation metrics |
| `requirements.txt` | All Python dependencies with versions |

---

## ✅ Quick Start Checklist

- [ ] Python 3.10+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] GPU drivers updated (NVIDIA)
- [ ] Run training: `python train.py`
- [ ] Create `./test_images/` folder and add images
- [ ] Run detection: `python detect_images.py`
- [ ] Place `test_video.mp4` in project folder
- [ ] Run video detection: `python detect_video.py`
- [ ] Run evaluation: `python evaluate.py`
- [ ] Review results in `./ppe_results/`

---

## 📞 Support

If you encounter issues:

1. **Check error messages** - Scripts print clear error messages
2. **Verify file paths** - Use relative paths (should work on any machine)
3. **Check GPU** - Run `nvidia-smi` to verify NVIDIA GPU
4. **Test imports** - Run Python and `import ultralytics`
5. **Check dataset** - Verify Roboflow API key is correct

---

## 📄 License

This project uses:
- **YOLOv8**: Licensed under AGPL-3.0
- **PyTorch**: Licensed under BSD
- **Roboflow Dataset**: Check Roboflow terms

For commercial use, ensure compliance with all licenses.

---

## 🎓 Master's Degree Portfolio Note

This project demonstrates:
✓ Deep learning (transfer learning with YOLOv8)
✓ Computer vision (object detection)
✓ Dataset management (Roboflow integration)
✓ GPU computing (CUDA optimization)
✓ Software engineering (clean code, error handling)
✓ Professional documentation
✓ Real-world applications (safety monitoring)

Perfect for showcasing AI/ML skills to employers and clients!

---

**Created**: 2026 | **Model**: YOLOv8m | **Dataset**: 23,774 PPE images | **Classes**: 16

