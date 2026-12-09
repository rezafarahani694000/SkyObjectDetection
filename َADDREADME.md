Hello ✌️
**Sky Object Detection System**

The "Sky Object Detection System" is a software solution based on artificial intelligence, deep learning, and computer vision, designed and implemented to identify and analyze objects within images and videos. Utilizing the **YOLOv8n** object detection algorithm, the system processes images and video frames to pinpoint detectable objects.

The core of the software is developed in **Python** and employs the YOLO AI model for object detection. The OpenCV library handles the acquisition, preparation, and processing of images and videos, while the graphical user interface (GUI) is built using the Streamlit framework. This architecture allows users to leverage the system's capabilities without requiring specialized programming knowledge.

Currently, the software offers two primary features. The first is **object detection in static images**: users upload an image, which the AI ​​model then analyzes to identify objects, marking them with bounding boxes. The system subsequently displays details such as the object category, the model's confidence score, the coordinates of the detected object, and the total count of identified items. Additionally, users can generate statistical reports and export data as a CSV file.

The second feature is **object detection in video files**. In this mode, the input video is broken down into sequential frames, with each frame analyzed individually by the AI ​​model. Once objects are detected, they are highlighted within the frames, resulting in a fully processed video output. Furthermore, the system can provide statistical data, including the number of processed frames, the total number of detections, the average confidence score, and a breakdown of detections by class.

Key features of this software include a professional, dark-themed graphical user interface (GUI), the ability to process both images and videos, visual display of results, generation of statistical reports, and data export capabilities. Additionally, the current version is configured to run on a central processing unit (CPU) without requiring a dedicated graphics card (GPU).

A primary objective for the future development of this system is to enhance its specialized capability in detecting aerial objects—specifically drones and micro-aerial vehicles (MAVs). To achieve this, the artificial intelligence model must be trained or fine-tuned using specialized imagery and training data tailored to the project's specific domain. Future plans also include implementing object tracking, assigning unique identifiers to detected targets, analyzing movement trajectories, and improving detection accuracy.

In summary, the **Intelligent Aerial Object Detection System** is a practical project within the fields of artificial intelligence and computer vision, serving as a foundational platform for the automated analysis of images and videos. By integrating deep learning algorithms with image processing tools, the software enables the identification, visualization, and extraction of information from visual data, with the potential to evolve into a more specialized and intelligent system.

Technical Specifications: Python | YOLOv8n | OpenCV | Streamlit | PyTorch | Pandas

Thank you! 💕
