from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("Pull DinD", "docker pull docker:dind", "01-pull-dind.png",
     "Download the Docker image that includes a Docker daemon."),
    ("Start the outer container", "docker run -d --privileged --name lab-dind docker:dind",
     "02-start-dind.png", "Privileged mode grants broad host access. Use only in a trusted lab."),
    ("Check the host engine", "docker ps", "03-outer-container.png",
     "The host engine lists the running lab-dind container."),
    ("Check the inner engine", "docker exec lab-dind docker version", "04-inner-engine.png",
     "The server section shows the Docker daemon inside lab-dind."),
    ("Run an inner container", "docker exec lab-dind docker run hello-world",
     "05-inner-hello-world.png", "The inner daemon runs hello-world and returns its output."),
    ("Inspect inner containers", "docker exec lab-dind docker ps -a",
     "06-inner-containers.png", "Exited (0) indicates the inner test completed successfully."),
]


def build():
    width, height = A4
    pdf = canvas.Canvas(str(ROOT / "RHEL-Docker-in-Docker-Walkthrough.pdf"), pagesize=A4)
    pdf.setTitle("Docker-in-Docker on RHEL")
    for index, (title, command, screenshot, description) in enumerate(STEPS, 1):
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.rect(0, height - 12, width, 12, fill=1, stroke=0)
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(36, height - 43, "RHEL / DOCKER LAB")
        pdf.setFont("Helvetica-Bold", 24)
        pdf.drawString(36, height - 85, f"{index}. {title}")
        pdf.setFont("Helvetica", 11)
        pdf.drawString(36, height - 111, description)
        pdf.setFillColor(colors.HexColor("#edf2f6"))
        pdf.roundRect(36, height - 161, width - 72, 32, 4, fill=1, stroke=0)
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.setFont("Courier", min(10, (width - 92) / (len(command) * 0.6)))
        pdf.drawString(46, height - 149, command)
        image = ImageReader(str(ROOT / "screenshots" / screenshot))
        iw, ih = image.getSize()
        scale = (width - 72) / iw
        pdf.drawImage(image, 36, height - 187 - ih * scale, iw * scale, ih * scale)
        pdf.setFont("Helvetica", 9)
        pdf.drawString(36, height - 204 - ih * scale, "Captured from the RHEL 10 VirtualBox terminal.")
        pdf.setStrokeColor(colors.HexColor("#c8d2dc"))
        pdf.line(36, 40, width - 36, 40)
        pdf.drawString(36, 25, "Docker-in-Docker on RHEL")
        pdf.drawRightString(width - 36, 25, f"{index} / {len(STEPS)}")
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    build()
