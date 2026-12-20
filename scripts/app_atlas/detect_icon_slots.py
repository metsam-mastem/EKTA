#!/usr/bin/env python3
"""Detect candidate icon cells in long Android app-drawer screenshots.

Requires Pillow and NumPy. Detection is heuristic and never resolves app identity.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image

SOURCES = {
    "APP-SRC-001": ("screen_1.jpg", 1, 4, False),
    "APP-SRC-002": ("screen_2.jpg", 2, 3, False),
    "APP-SRC-003": ("screen_3.jpg", 3, 2, False),
    "APP-SRC-004": ("screen_4.jpg", 4, 1, True),
}
X_BOUNDS = ((50,340),(340,630),(630,920),(920,1220))

def smooth(values: np.ndarray, width: int = 25) -> np.ndarray:
    return np.convolve(values.astype(np.float64), np.ones(width)/width, mode="same")

def choose_peaks(signal: np.ndarray, threshold: float, min_distance: int) -> list[int]:
    local=[i for i in range(1,len(signal)-1)
           if signal[i]>=threshold and signal[i]>=signal[i-1] and signal[i]>signal[i+1]]
    selected=[]
    for pos in sorted(local,key=lambda p:signal[p],reverse=True):
        if all(abs(pos-other)>=min_distance for other in selected):
            selected.append(pos)
    return sorted(selected)

def main() -> int:
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--threshold",type=float,default=100.0)
    p.add_argument("--min-distance",type=int,default=230)
    args=p.parse_args()
    crop_root=args.output_dir/"assets"/"crops"
    crop_root.mkdir(parents=True,exist_ok=True)
    slots=[]; report={"algorithm":"horizontal-bright-pixel-projection-v1","review_required":True,"sources":{}}
    for sid,(filename,supplied_order,alpha_order,skip_header) in SOURCES.items():
        im=Image.open(args.source_dir/filename).convert("RGB")
        gray=np.asarray(im.convert("L"))
        activity=(gray[:,70:1170]>55).sum(axis=1)
        signal=smooth(activity)
        peaks=choose_peaks(signal,args.threshold,args.min_distance)
        peaks=[y for y in peaks if y>180 and y<im.height-180]
        if skip_header and peaks and peaks[0]<300:
            peaks=peaks[1:]
        src_dir=crop_root/sid
        src_dir.mkdir(parents=True,exist_ok=True)
        for ri,cy in enumerate(peaks,1):
            for ci,(x0,x1) in enumerate(X_BOUNDS,1):
                y0=max(0,cy-150); y1=min(im.height,cy+220)
                crop_name=f"r{ri:03d}_c{ci:02d}.jpg"
                im.crop((x0,y0,x1,y1)).save(src_dir/crop_name,quality=94)
                slot={
                    "slot_id":f"{sid}-R{ri:03d}-C{ci:02d}",
                    "source_image_id":sid,
                    "supplied_file_order":supplied_order,
                    "inferred_alphabetical_order":alpha_order,
                    "row_index_candidate":ri,
                    "column_index_candidate":ci,
                    "bounding_box_px":{"x":x0,"y":y0,"width":x1-x0,"height":y1-y0},
                    "icon_region_px":{"x":max(0,(x0+x1)//2-90),"y":max(0,cy-95),"width":180,"height":180},
                    "crop_path":f"assets/crops/{sid}/{crop_name}",
                    "slot_status":"CANDIDATE_REQUIRES_VISUAL_CONFIRMATION",
                    "matched_observation_id":None,
                    "label":None,
                    "review_notes":"Projection-derived candidate; inspect crop before matching to a label or app identity."
                }
                slots.append(slot)
        report["sources"][sid]={"file":filename,"dimensions":[im.width,im.height],"candidate_rows":len(peaks),"candidate_slots":len(peaks)*4,"row_centers_y":peaks,"review_required":True}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    with (args.output_dir/"icon-slots.jsonl").open("w",encoding="utf-8") as f:
        for slot in slots:f.write(json.dumps(slot,ensure_ascii=False)+"\n")
    report["total_candidate_slots"]=len(slots)
    report["candidate_observations_currently_catalogued"]=832
    report["difference_vs_observation_count"]=len(slots)-832
    report["interpretation"]="Reconciliation queue only; not a certified missing-app count. Header rows, partial rows and dark icons require visual review."
    (args.output_dir/"slot-detection-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"total_candidate_slots":len(slots),"source_counts":{k:v["candidate_slots"] for k,v in report["sources"].items()},"difference_vs_832":len(slots)-832},ensure_ascii=False,indent=2))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
