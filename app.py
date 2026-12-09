
import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from pathlib import Path

st.set_page_config(
    page_title="سامانه هوشمند تشخیص اشیای آسمانی",
    page_icon="🌌",
    layout="wide"
)

st.markdown("""

<style>

<style>
.stApp {
    background: linear-gradient(135deg, #080f1c 0%, #101c2d 55%, #0b1422 100%);
    color: #e8f0fa;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #101b2b;
    border-left: 1px solid #263b50;
}

[data-testid="stSidebar"] * {
    color: #dce8f5;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: #f1f6fc !important;
    font-weight: 700;
}

p, label {
    color: #bdcbdc;
}

.hero {
    background: linear-gradient(115deg, #142b45, #172638 65%, #123b49);
    padding: 32px;
    border-radius: 18px;
    border: 1px solid #31536c;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.22);
}

.panel {
    background: linear-gradient(145deg, #19283a, #142132);
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #30465c;
    min-height: 145px;
    box-shadow: 0 8px 22px rgba(0,0,0,0.16);
}

.panel h3 {
    color: #67d5d0 !important;
}

.small {
    color: #a9bbcf;
    font-size: 14px;
}

.stButton button {
    background: linear-gradient(90deg, #087f8c, #16a6a1);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 44px;
    font-weight: 600;
}

.stButton button:hover {
    background: #20b9b0;
    color: white;
    border: none;
}

[data-testid="stFileUploader"] {
    background: #152438;
    border: 1px dashed #3a7183;
    border-radius: 14px;
    padding: 16px;
}

.stAlert {
    border-radius: 12px;
}

/* اصلاح پس‌زمینه اصلی */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main {
    background: #0b1422 !important;
    color: #e8f0fa !important;
}

/* خوانایی عنوان‌ها */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #f1f6fc !important;
}

/* خوانایی متن‌ها و گزارش‌ها */
.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #d5e1ef;
}

/* پس‌زمینه جدول گزارش */
[data-testid="stDataFrame"] {
    background: #172638 !important;
    border: 1px solid #30465c;
    border-radius: 12px;
}

/* رنگ نوشته‌های جدول */
[data-testid="stDataFrame"] * {
    color: #e8f0fa !important;
}

/* کارت‌های آمار */
[data-testid="stMetric"] {
    background: #172638;
    border: 1px solid #30465c;
    border-radius: 12px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #55d6cf !important;
}

</style>

""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🌌 سامانه آسمان")
    st.markdown("---")
    page = st.radio(
        "منوی اصلی",
        ["داشبورد", "تشخیص تصویر", "تشخیص ویدئو", "درباره نرم‌افزار"]
    )
    st.markdown("---")
    st.caption("نسخه اولیه رابط کاربری")

st.markdown("""
<div class="hero">
    <h1>🌌 سامانه هوشمند تشخیص اشیای آسمانی</h1>
    <p>سامانه تحلیل تصاویر و ویدئو با استفاده از هوش مصنوعی</p>
</div>
""", unsafe_allow_html=True)

if page == "داشبورد":
    st.subheader("داشبورد مدیریت")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="panel">
            <h3>🖼️ تشخیص تصویر</h3>
            <p class="small">تحلیل و شناسایی اشیاء در تصاویر</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="panel">
            <h3>🎞️ تشخیص ویدئو</h3>
            <p class="small">پردازش و تحلیل فایل‌های ویدئویی</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="panel">
            <h3>📊 گزارش تحلیل</h3>
            <p class="small">نمایش اطلاعات و نتایج تشخیص</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### وضعیت سامانه")
    st.info("رابط کاربری آماده است. موتور تشخیص در مرحله بعد متصل خواهد شد.")


elif page == "تشخیص تصویر":
    st.subheader("تشخیص هوشمند اشیاء در تصویر")

    uploaded_file = st.file_uploader(
        "تصویر موردنظر را انتخاب کنید",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        image_bytes = np.frombuffer(uploaded_file.read(), np.uint8)
        image = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

        if image is not None:
            st.image(
                cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
                caption="تصویر ورودی",
                use_container_width=True
            )

            if st.button("شروع تشخیص"):
                with st.spinner("در حال تحلیل تصویر..."):
                    model_path = Path(__file__).parent / "yolov8n.pt"
                    model = YOLO(str(model_path))

                    results = model.predict(
                        source=image,
                        imgsz=640,
                        device="cpu",
                        conf=0.20,
                        iou=0.10,
                        verbose=False
                    )

                    result = results[0]
                    annotated = cv2.cvtColor(
                        result.plot(),
                        cv2.COLOR_BGR2RGB
                    )

                    st.success("تحلیل تصویر به پایان رسید.")
                    st.image(
                        annotated,
                        caption="نتیجه تشخیص",
                        use_container_width=True
                    )

                    
                    st.subheader("گزارش اشیاء شناسایی‌شده")

                    if len(result.boxes) > 0:
                        import pandas as pd
                        from collections import Counter

                        detections = []

                        for box in result.boxes:
                            class_id = int(box.cls.item())
                            name = model.names[class_id]
                            confidence = float(box.conf.item())

                            x1, y1, x2, y2 = box.xyxy[0].tolist()

                            detections.append({
                                "نام شیء": name,
                                "درصد اطمینان": round(confidence * 100, 2),
                                "مختصات X1": round(x1, 1),
                                "مختصات Y1": round(y1, 1),
                                "مختصات X2": round(x2, 1),
                                "مختصات Y2": round(y2, 1)
                            })

                        counts = Counter(
                            item["نام شیء"] for item in detections
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "تعداد کل اشیاء",
                                len(detections)
                            )

                        with col2:
                            st.metric(
                                "تعداد کلاس‌های شناسایی‌شده",
                                len(counts)
                            )

                        st.markdown("### تعداد اشیاء به تفکیک نوع")

                        for name, count in counts.items():
                            st.write(f"**{name}**: {count}")

                        st.markdown("### جدول جزئیات تشخیص")

                        df = pd.DataFrame(detections)
                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )

                        csv_data = df.to_csv(
                            index=False
                        ).encode("utf-8-sig")

                        st.download_button(
                            "دانلود گزارش Excel-compatible (CSV)",
                            data=csv_data,
                            file_name="detection_report.csv",
                            mime="text/csv"
                        )

                    else:
                        st.warning("شیئی شناسایی نشد.")

                        st.warning("شیئی شناسایی نشد.")
        else:
            st.error("خواندن تصویر امکان‌پذیر نیست.")


elif page == "تشخیص ویدئو":
    st.subheader("تشخیص هوشمند اشیاء در ویدئو")

    uploaded_video = st.file_uploader(
        "فایل ویدئویی را انتخاب کنید",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_video is not None:
        st.video(uploaded_video)

        if st.button("شروع پردازش ویدئو"):
            import tempfile

            model_path = Path(__file__).parent / "yolov8n.pt"
            model = YOLO(str(model_path))

            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".mp4"
            ) as temp_input:
                temp_input.write(uploaded_video.getvalue())
                input_path = temp_input.name

            output_path = str(
                Path(tempfile.gettempdir()) / "sky_video_detected.mp4"
            )

            cap = cv2.VideoCapture(input_path)

            if not cap.isOpened():
                st.error("باز کردن فایل ویدئو امکان‌پذیر نیست.")
            else:
                fps = cap.get(cv2.CAP_PROP_FPS)
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

                if fps <= 0:
                    fps = 25

                writer = cv2.VideoWriter(
                    output_path,
                    cv2.VideoWriter_fourcc(*"mp4v"),
                    fps,
                    (width, height)
                )

                progress = st.progress(0)
                status = st.empty()

                
                total_frames = int(
                    cap.get(cv2.CAP_PROP_FRAME_COUNT)
                )

                frame_number = 0

                from collections import Counter

                video_detections = Counter()
                confidence_sum = 0.0

                while True:

                    ret, frame = cap.read()
                    if not ret:
                        break

                    result = model.predict(
                        source=frame,
                        imgsz=416,
                        device="cpu",
                        conf=0.20,
                        iou=0.10,
                        verbose=False
                    )[0]

                    for box in result.boxes:
                        class_id = int(box.cls.item())
                        name = model.names[class_id]
                        confidence = float(box.conf.item())

                        video_detections[name] += 1
                        confidence_sum += confidence


                    writer.write(result.plot())
                    frame_number += 1

                    if total_frames > 0:
                        progress.progress(
                            min(frame_number / total_frames, 1.0)
                        )

                    status.write(
                        f"پردازش فریم {frame_number} از {total_frames}"
                    )

                cap.release()
                writer.release()

                st.subheader("گزارش آماری پردازش ویدئو")

                total_detections = sum(video_detections.values())

                average_confidence = (
                    confidence_sum / total_detections * 100
                    if total_detections > 0 else 0
                )

                col1, col2, col3 = st.columns(3)

                col1.metric("تعداد فریم پردازش‌شده", frame_number)
                col2.metric("تعداد کل تشخیص‌ها", total_detections)
                col3.metric("میانگین اطمینان", f"{average_confidence:.1f}%")

                st.markdown("### تعداد تشخیص به تفکیک نوع")

                if total_detections > 0:
                    for name, count in video_detections.items():
                        st.write(f"**{name}**: {count}")

                    import pandas as pd

                    video_df = pd.DataFrame([
                        {"نام شیء": name, "تعداد تشخیص": count}
                        for name, count in video_detections.items()
                    ])

                    st.dataframe(
                        video_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    csv_data = video_df.to_csv(
                        index=False
                    ).encode("utf-8-sig")

                    st.download_button(
                        "دانلود گزارش آماری ویدئو",
                        data=csv_data,
                        file_name="video_report.csv",
                        mime="text/csv"
                    )
                else:
                    st.warning("هیچ شیئی در ویدئو شناسایی نشد.")


                st.success("پردازش ویدئو به پایان رسید.")

                st.video(output_path)

                with open(output_path, "rb") as video_file:
                    st.download_button(
                        "دانلود ویدئوی پردازش‌شده",
                        data=video_file,
                        file_name="sky_video_detected.mp4",
                        mime="video/mp4"
                    )

elif page == "درباره نرم‌افزار":
    st.subheader("درباره نرم‌افزار")
    st.write("سامانه هوشمند تشخیص اشیای آسمانی")
    st.write("طراحی‌شده با Python، Streamlit و YOLO")
    st.write("نسخه اولیه1")
