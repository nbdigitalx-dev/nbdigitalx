import os
from datetime import datetime


def generate_nepali_script(topic: str) -> str:
    return (
        f"आजको विषय: {topic}।\n"
        "यो ६० सेकेन्डको छोटो जानकारी हो।\n"
        "थप यस्तै भिडियोका लागि NBdigitalX फलो गर्नुहोस्।"
    )


def create_video_job(topic: str) -> dict:
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    script_text = generate_nepali_script(topic)
    script_path = os.path.join(output_dir, f"script_{timestamp}.txt")

    with open(script_path, "w", encoding="utf-8") as f:
        f.write(script_text)

    return {
        "status": "queued_starter",
        "topic": topic,
        "format": "9:16 vertical",
        "duration_seconds": 60,
        "script_saved": script_path,
        "note": "यो पहिलो starter हो। Voice, scene र MP4 rendering चरणबद्ध रूपमा यहाँ जोडिन्छ।"
    }
