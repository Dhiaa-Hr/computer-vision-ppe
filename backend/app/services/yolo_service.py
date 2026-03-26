import cv2
import uuid
import shutil
from pathlib import Path
from app.core import config
from app.core.model_loader import ModelLoader

class YOLOService:
    @staticmethod
    def get_class_status(class_name):
        if class_name in config.SAFE_CLASSES: return "SAFE"
        if class_name in config.VIOLATION_CLASSES: return "VIOLATION"
        return "NEUTRAL"

    @staticmethod
    def process_image(file_path: Path):
        model = ModelLoader.get_model()
        results = model.predict(source=str(file_path), conf=0.45, verbose=False)
        
        detections = []
        safe_count = 0
        violation_count = 0
        
        img_cv = cv2.imread(str(file_path))
        
        for r in results:
            for box in r.boxes:
                cls_idx = int(box.cls[0])
                cls_name = model.names[cls_idx]
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].tolist()
                
                status = YOLOService.get_class_status(cls_name)
                if status == "SAFE": safe_count += 1
                elif status == "VIOLATION": violation_count += 1
                
                detections.append({
                    "class": cls_name,
                    "confidence": round(conf, 2),
                    "box": [round(x, 1) for x in xyxy],
                    "status": status
                })
                
                x1, y1, x2, y2 = map(int, xyxy)
                color = (0, 255, 0) if status == "SAFE" else (0, 0, 255) if status == "VIOLATION" else (0, 255, 255)
                cv2.rectangle(img_cv, (x1, y1), (x2, y2), color, 2)
                cv2.putText(img_cv, f"{cls_name} {conf:.2f}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        processed_name = f"detected_{file_path.name}"
        processed_path = config.PROCESSED_DIR / processed_name
        cv2.imwrite(str(processed_path), img_cv)

        return {
            "original_url": f"/static/uploads/{file_path.name}",
            "processed_url": f"/static/processed/{processed_name}",
            "stats": {"safe": safe_count, "violations": violation_count, "total": len(detections)},
            "detections": detections
        }

    @staticmethod
    def process_video(file_path: Path):
        model = ModelLoader.get_model()
        file_id = str(uuid.uuid4())
        
        results = model.predict(source=str(file_path), conf=0.45, save=True, project=str(config.PROCESSED_DIR), name=file_id)
        
        save_dir = config.PROCESSED_DIR / file_id
        saved_file = list(save_dir.glob("*.mp4"))[0] if list(save_dir.glob("*.mp4")) else None
        
        if not saved_file:
            raise Exception("Video processing failed")

        final_name = f"processed_{file_path.name}"
        final_path = config.PROCESSED_DIR / final_name
        shutil.move(str(saved_file), str(final_path))
        shutil.rmtree(str(save_dir))

        return {"processed_url": f"/static/processed/{final_name}"}
