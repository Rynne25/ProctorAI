import os
from typing import Tuple, List, Optional
import numpy as np
from ultralytics import YOLO

from src.config import get_config


import os
from typing import Tuple, List, Optional, Dict, Any
import numpy as np
from ultralytics import YOLO

from src.config import get_config


class YoloDetector:
    """Bộ nhận diện thiết bị linh hoạt (YOLO11) với động cơ quy tắc đa thiết bị mở rộng."""

    def __init__(self, model_path: Optional[str] = None):
        self.cfg = get_config()
        self.model_path = model_path or self.cfg.yolo.model_path

        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Không tìm thấy mô hình YOLO tại: {self.model_path}")

        self.model = YOLO(self.model_path)
        self.classes: Dict[int, str] = self.model.names if hasattr(self.model, "names") else {}
        print(f"📦 [YOLO Detector] Đã nạp model: {os.path.basename(self.model_path)} | Số lớp ({len(self.classes)}): {list(self.classes.values())}")

    def _match_rule(self, raw_name: str, device_rules: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], str]:
        """Tra cứu quy tắc thông minh theo tên lớp, aliases và từ khóa heuristic."""
        import re
        name_clean = raw_name.lower().strip()

        # 1. Khớp chính xác tên key hoặc alias trong config.yaml
        for key, rule in device_rules.items():
            if key.lower().strip() == name_clean:
                return rule, rule.get("label", key.upper())
            for alias in rule.get("aliases", []):
                if alias.lower().strip() == name_clean:
                    return rule, rule.get("label", key.upper())

        # 2. Phân tích tập từ khóa theo ranh giới từ (Ưu tiên thiết bị chuyên biệt trước)
        words = set(re.findall(r"[a-z0-9]+", name_clean))

        # Ưu tiên Tai nghe / Headphones trước Phone (để 'earphone'/'headphone' không bị bắt nhầm vào 'phone')
        if any(w in words for w in ["earphone", "earphones", "headphone", "headphones", "airpod", "airpods", "earbuds", "audio"]):
            rule = device_rules.get("earphone", {})
            return rule, rule.get("label", "TAI NGHE")

        # Đồng hồ thông minh
        if any(w in words for w in ["smartwatch", "watch", "clock"]):
            rule = device_rules.get("smartwatch", {})
            return rule, rule.get("label", "ĐỒNG HỒ THÔNG MINH")

        # Máy tính cầm tay Casio (Hợp lệ)
        if any(w in words for w in ["calculator", "calc", "casio"]):
            rule = device_rules.get("calculator", {})
            return rule, rule.get("label", "MÁY TÍNH CẦM TAY")

        # Sách vở / Tài liệu
        if any(w in words for w in ["book", "notebook", "paper", "document", "notes"]):
            rule = device_rules.get("book", {})
            return rule, rule.get("label", "TÀI LIỆU")

        # Máy tính phụ / Tablet
        if any(w in words for w in ["laptop", "computer", "tablet", "ipad"]):
            rule = device_rules.get("laptop", {})
            return rule, rule.get("label", "MÁY TÍNH PHỤ / TABLET")

        # Điện thoại thông minh (kiểm tra sau tai nghe)
        if any(w in words for w in ["phone", "cell", "mobile", "smartphone", "iphone", "telephone"]):
            rule = device_rules.get("phone", {})
            return rule, rule.get("label", "ĐIỆN THOẠI")

        return None, raw_name.upper()

    def detect(self, frame: np.ndarray) -> Tuple[Optional[str], List[Tuple[List[int], str, Tuple[int, int, int]]]]:
        """Quét các vật thể trong khung hình và trả về (violation_text, bboxes)."""
        violation: Optional[str] = None
        bboxes: List[Tuple[List[int], str, Tuple[int, int, int]]] = []

        results = self.model(frame, verbose=False)
        device_rules = self.cfg.yolo.device_rules or {}

        for r in results:
            for box in r.boxes:
                conf = float(box.conf[0])
                if conf < self.cfg.yolo.confidence_threshold:
                    continue

                cls_id = int(box.cls[0])
                raw_name = self.model.names[cls_id] if hasattr(self.model, "names") else str(cls_id)
                coords = list(map(int, box.xyxy[0]))

                matched_rule, display_label = self._match_rule(raw_name, device_rules)

                if matched_rule:
                    label = f"{display_label} ({conf:.0%})"
                    color = tuple(matched_rule.get("color", [0, 0, 255]))
                    is_violation = matched_rule.get("is_violation", True)
                    warning_text = matched_rule.get("warning_text", f"Phát hiện {display_label}")

                    if is_violation and violation is None:
                        violation = warning_text

                    bboxes.append((coords, label, color))
                else:
                    # Mặc định vật thể lạ ngoài danh mục cho phép (cảnh báo màu cam)
                    label = f"VẬT THỂ LẠ: {display_label} ({conf:.0%})"
                    bboxes.append((coords, label, (0, 165, 255)))
                    if violation is None:
                        violation = f"Phát hiện {display_label}"

        return violation, bboxes
