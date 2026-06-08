"""Professional PDF report generation with embedded leaf photograph and local transliterations."""

from __future__ import annotations

import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Any

from fpdf import FPDF
from PIL import Image

from cropguard.utils import safe_text
from cropguard.weather_service import WeatherData

logger = logging.getLogger(__name__)

# Transliteration mapping to prevent FPDF Latin-1 unicode crashes while providing regional context
TRANSLIT_MAP = {
    "hi": {
        "CropGuard AI - Disease Report": "CropGuard AI - Fasal Rog Diagnostic Report",
        "Generated": "Utpanna Kiya Gaya",
        "Location": "Sthan",
        "DETECTION RESULT": "NAIDANIK PARINAM (DIAGNOSTIC RESULT)",
        "Disease:": "Fasal ka Rog (Disease):",
        "Crop:": "Fasal (Crop):",
        "Cause:": "Rog ka Karan (Cause):",
        "Severity:": "Tivrata (Severity):",
        "Confidence:": "Vishwas (Confidence):",
        "SYMPTOMS": "ROG KE LAKSHAN (SYMPTOMS)",
        "RECOMMENDED MEDICINES": "SIPHARISH KI GAYI DAVAEN (MEDICINES)",
        "ORGANIC ALTERNATIVES": "JAIVIK VIKALP (ORGANIC REMEDIES)",
        "PREVENTION STEPS": "ROKTHAM KE UPAY (PREVENTIONS)",
        "DO NOT": "KYA NA KAREN (DO NOT)",
        "WEATHER CONDITIONS": "MAUSAM KI STHITI (WEATHER)",
        "Temperature:": "Tapmaan:",
        "Humidity:": "Aardrata (Humidity):",
        "Condition:": "Mausam:"
    },
    "mr": {
        "CropGuard AI - Disease Report": "CropGuard AI - Peak Rog Diagnostic Report",
        "Generated": "Tayaar Kele",
        "Location": "Thikaan",
        "DETECTION RESULT": "PEAK ROG NIDAN NIKAL (DIAGNOSTIC RESULT)",
        "Disease:": "Pikacha Rog (Disease):",
        "Crop:": "Peeka (Crop):",
        "Cause:": "Rogache Kaaran (Cause):",
        "Severity:": "Tivrata (Severity):",
        "Confidence:": "Vishwas (Confidence):",
        "SYMPTOMS": "ROGACHI LAKSHANE (SYMPTOMS)",
        "RECOMMENDED MEDICINES": "SHIFARAS KELELI AUSHDHE (MEDICINES)",
        "ORGANIC ALTERNATIVES": "SENDRIY PARYAY (ORGANIC REMEDIES)",
        "PREVENTION STEPS": "PRATIBANDHATMAK UPAY (PREVENTIONS)",
        "DO NOT": "KAY KARU NAYE (DO NOT)",
        "WEATHER CONDITIONS": "HAVAMANACHI STHITI (WEATHER)",
        "Temperature:": "Tapmaan:",
        "Humidity:": "Aardrata (Humidity):",
        "Condition:": "Havaamaan:"
    }
}


def build_pdf_report(
    *,
    class_key: str,
    info: dict[str, Any],
    confidence: float,
    weather: WeatherData | None,
    city: str,
    leaf_image: Image.Image | None = None,
    lang: str = "en"
) -> bytes:
    # 1. Thread-safe PIL Image to local file save
    temp_img_path: Path | None = None
    if leaf_image:
        try:
            import uuid
            data_dir = Path(__file__).resolve().parent.parent / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            temp_img_path = data_dir / f"temp_report_{int(datetime.now().timestamp())}_{uuid.uuid4().hex[:8]}.png"
            
            # Scale image for PDF standard DPI
            scaled = leaf_image.copy()
            scaled.thumbnail((500, 500))
            scaled.save(temp_img_path, format="PNG")
        except Exception as img_exc:
            logger.warning("Could not scale/save leaf image for PDF: %s", img_exc)
            temp_img_path = None

    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_left_margin(15)
        pdf.set_right_margin(15)
        pdf.set_top_margin(15)
        pdf.set_auto_page_break(auto=True, margin=15)

        page_w = pdf.w - pdf.l_margin - pdf.r_margin

        # Transliteration helpers
        def tr(text: str) -> str:
            if lang == "en":
                return text
            return TRANSLIT_MAP.get(lang, {}).get(text, text)

        # Header Block
        pdf.set_fill_color(6, 78, 59)  # Premium deep green
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Arial", "B", 18)
        pdf.cell(page_w, 16, tr("CropGuard AI - Disease Report"), 0, 1, "C", fill=True)
        pdf.ln(3)

        # Report Metadata Row
        pdf.set_text_color(100, 100, 100)
        pdf.set_font("Arial", "", 10)
        pdf.cell(
            page_w,
            5,
            f"{tr('Generated')}: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            0,
            1,
        )
        if city:
            pdf.cell(page_w, 5, f"{tr('Location')}: {safe_text(city)}", 0, 1)
        pdf.ln(4)

        # Helper to draw colored sections
        def section(title: str) -> None:
            pdf.set_fill_color(6, 78, 59)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font("Arial", "B", 11)
            pdf.cell(page_w, 9, f"  {tr(title)}", 0, 1, "L", fill=True)
            pdf.set_text_color(40, 40, 40)
            pdf.set_font("Arial", "", 11)
            pdf.ln(1.5)

        def row(label: str, value: Any) -> None:
            pdf.set_text_color(40, 40, 40)
            pdf.set_font("Arial", "B", 10.5)
            label_w = 48
            value_w = page_w - label_w
            pdf.cell(label_w, 7, safe_text(tr(label)), 0, 0)
            pdf.set_font("Arial", "", 10.5)
            pdf.multi_cell(value_w, 7, safe_text(str(value)))
            pdf.set_xy(pdf.l_margin, pdf.get_y())

        # Section 1: Diagnosis Details
        section("DETECTION RESULT")
        row("Disease:", info.get("common_name", class_key))
        row("Crop:", info.get("crop", "Unknown"))
        row("Cause:", info.get("cause", "Unknown"))
        row("Severity:", info.get("severity", "Unknown"))
        row("Confidence:", f"{confidence:.1f}%")
        pdf.ln(4)

        # Section 2: Embedded Leaf Photograph Card
        if temp_img_path and temp_img_path.is_file():
            try:
                # Add image box at center
                img_h = 60
                img_w = 60
                pdf.set_fill_color(240, 244, 241)
                pdf.rect(pdf.get_x(), pdf.get_y(), page_w, img_h + 8, "F")
                
                # Image print
                pdf.image(
                    str(temp_img_path),
                    x=pdf.get_x() + (page_w - img_w) / 2,
                    y=pdf.get_y() + 4,
                    w=img_w,
                    h=img_h
                )
                pdf.set_y(pdf.get_y() + img_h + 12)
            except Exception as e_pdf_img:
                logger.warning("FPDF failed to embed image: %s", e_pdf_img)
                pdf.ln(4)

        # Section 3: Symptoms
        if info.get("symptoms"):
            section("SYMPTOMS")
            for symptom in info["symptoms"]:
                pdf.set_font("Arial", "", 10.5)
                pdf.cell(7, 6.5, "-", 0, 0)
                pdf.multi_cell(page_w - 7, 6.5, safe_text(symptom))
            pdf.ln(3)

        # Section 4: Recommended Medicines
        if info.get("medicines"):
            chemical_meds = [m for m in info["medicines"] if m.get("name") != "No chemical cure available"]
            if chemical_meds:
                section("RECOMMENDED MEDICINES")
                for med in chemical_meds:
                    pdf.set_font("Arial", "B", 10.5)
                    pdf.multi_cell(page_w, 6.5, f"* {safe_text(med['name'])}")
                    pdf.set_font("Arial", "", 9.5)
                    pdf.set_text_color(80, 80, 80)
                    pdf.cell(10, 5.5, "", 0, 0)
                    pdf.multi_cell(
                        page_w - 10,
                        5.5,
                        f"Dose: {safe_text(med.get('dose', ''))}  |  "
                        f"Frequency: {safe_text(med.get('frequency', ''))}",
                    )
                    pdf.set_text_color(40, 40, 40)
                pdf.ln(3)

        # Section 5: Organic remedies
        if info.get("organic_alternatives"):
            section("ORGANIC ALTERNATIVES")
            for item in info["organic_alternatives"]:
                pdf.cell(7, 6.5, "-", 0, 0)
                pdf.multi_cell(page_w - 7, 6.5, safe_text(item))
            pdf.ln(3)

        # Section 6: Prevention
        if info.get("prevention"):
            section("PREVENTION STEPS")
            for index, step in enumerate(info["prevention"], 1):
                pdf.cell(9, 6.5, f"{index}.", 0, 0)
                pdf.multi_cell(page_w - 9, 6.5, safe_text(step))
            pdf.ln(3)

        # Section 7: Do Not
        if info.get("do_not"):
            section("DO NOT")
            for item in info["do_not"]:
                pdf.cell(7, 6.5, "X", 0, 0)
                pdf.multi_cell(page_w - 7, 6.5, safe_text(item))
            pdf.ln(3)

        # Section 8: Weather Risk Index
        if weather:
            section("WEATHER CONDITIONS")
            row("City:", weather.city)
            row("Temperature:", f"{weather.temp} C")
            row("Humidity:", f"{weather.humidity}%")
            row("Condition:", weather.description)

        pdf.ln(8)
        pdf.set_font("Arial", "I", 8.5)
        pdf.set_text_color(150, 150, 150)
        pdf.cell(
            page_w,
            5,
            "CropGuard AI v4.0  |  VI Sem B.Tech CS Mini Project 2025-26",
            0,
            1,
            "C",
        )

        return bytes(pdf.output())

    finally:
        # Guarantee cleanup of temporary image file
        if temp_img_path and temp_img_path.is_file():
            try:
                os.remove(temp_img_path)
            except Exception as e_del:
                logger.warning("Could not delete temporary image file: %s", e_del)
