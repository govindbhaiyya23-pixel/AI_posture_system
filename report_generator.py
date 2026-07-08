import os
import matplotlib.pyplot as plt

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet


def save_graph(df, column, title, ylabel, filename):

    os.makedirs("graphs", exist_ok=True)

    plt.figure(figsize=(10, 4))

    plt.plot(df[column], linewidth=2)

    plt.title(title)

    plt.xlabel("Frame")

    plt.ylabel(ylabel)

    plt.grid(True)

    path = os.path.join("graphs", filename)

    plt.savefig(path)

    plt.close()

    return path


def generate_report(
        filename,
        session_time,
        avg_score,
        bad_time,
        alerts,
        dataframe):

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    score_graph = save_graph(
        dataframe,
        "Score",
        "Posture Score vs Time",
        "Score",
        "score_graph.png"
    )

    neck_graph = save_graph(
        dataframe,
        "Neck",
        "Neck Angle vs Time",
        "Degrees",
        "neck_graph.png"
    )

    spine_graph = save_graph(
        dataframe,
        "Spine",
        "Spine Angle vs Time",
        "Degrees",
        "spine_graph.png"
    )

    distance_graph = save_graph(
        dataframe,
        "Distance",
        "Distance From Camera",
        "Distance",
        "distance_graph.png"
    )

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(
        Paragraph(
            "<b>AI POSTURE DETECTION REPORT</b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            f"Session Duration : {int(session_time)} sec",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"Average Posture Score : {avg_score:.2f}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"Bad Posture Time : {int(bad_time)} sec",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            f"Total Alerts : {alerts}",
            styles["BodyText"]
        )
    )

    story.append(
        Paragraph(
            "<br/><b>Posture Score vs Time</b>",
            styles["Heading2"]
        )
    )

    story.append(Image(score_graph, width=450, height=220))

    story.append(
        Paragraph(
            "<br/><b>Neck Angle vs Time</b>",
            styles["Heading2"]
        )
    )

    story.append(Image(neck_graph, width=450, height=220))

    story.append(
        Paragraph(
            "<br/><b>Spine Angle vs Time</b>",
            styles["Heading2"]
        )
    )

    story.append(Image(spine_graph, width=450, height=220))

    story.append(
        Paragraph(
            "<br/><b>Distance From Camera</b>",
            styles["Heading2"]
        )
    )

    story.append(Image(distance_graph, width=450, height=220))

    if avg_score >= 90:
        recommendation = "Excellent posture maintained."

    elif avg_score >= 75:
        recommendation = "Good posture. Minor improvements recommended."

    elif avg_score >= 60:
        recommendation = "Average posture. Avoid prolonged slouching."

    else:
        recommendation = "Poor posture detected frequently. Maintain an upright sitting position."

    story.append(
        Paragraph(
            "<br/><b>Recommendation</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            recommendation,
            styles["BodyText"]
        )
    )

    doc.build(story)