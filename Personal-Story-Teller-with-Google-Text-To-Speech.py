import io
import os
import gradio as gr
from gtts import gTTS
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

# =====================================================================
# STEP 1: INITIALIZE IBM WATSONX API CREDENTIALS AND MODEL TARGET
# =====================================================================

# Define credentials for IBM Cloud watsonx.ai service
credentials = Credentials(
    url="https://us-south.ml.cloud.ibm.com"
)

# Set pre-configured project workspace ID
project_id = "skills-network"

# Target specific Mistral LLM model identifier
model_id = 'mistralai/mistral-medium-2505'

# Define generation parameters (Greedy decoding for deterministic output)
params = {
    GenParams.DECODING_METHOD: "greedy",
    GenParams.MAX_NEW_TOKENS: 1000,
}

# Instantiate the ModelInference execution engine
model = ModelInference(
    model_id=model_id,
    credentials=credentials,
    project_id=project_id,
    params=params,
)


# =====================================================================
# STEP 2: DEFINE CORE STORYTELLER AND AUDIO GENERATION PIPELINE
# =====================================================================

def storyteller_pipeline(topic: str):
    """
    Generates an educational story using Mistral Medium LLM as a single plain English 
    paragraph without headings, titles, or commas, and converts it to audio narration.
    """
    if not topic.strip():
        return "Please provide a valid topic to generate the story.", None

    # Construct a strictly constrained prompt for single-paragraph English output
    prompt = f"""Write an engaging and educational story about {topic} for beginners in English.
            The entire story must be written as a single plain paragraph without any line breaks.
            Do not include any headings titles or subtitles.
            Do not use any commas anywhere in the story.
            Keep the sentences clear simple and continuously flowing for text-to-speech reading."""

    # 1. Execute LLM Text Generation
    try:
        raw_story_text = model.generate_text(prompt=prompt)
        
        # Post-processing filter: Remove commas, line breaks, and extra spaces
        clean_story_text = raw_story_text.replace(",", "").replace("\n", " ").strip()
    except Exception as error:
        return f"Error encountered during LLM generation: {str(error)}", None

    # 2. Convert Cleaned Text to Speech using gTTS Engine
    try:
        # Initialize Google TTS with English language setting
        tts = gTTS(text=clean_story_text, lang='en', slow=False)
        
        # Stream audio directly into an in-memory binary buffer (RAM)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)  # Reset buffer cursor to byte 0 for reading

        # Export binary buffer to a temporary file for Gradio Audio playback component
        output_audio_path = "mistral_story_narration.mp3"
        with open(output_audio_path, "wb") as audio_file:
            audio_file.write(audio_bytes.read())

        return clean_story_text, output_audio_path
    except Exception as error:
        return clean_story_text, None


# =====================================================================
# STEP 3: CONSTRUCT GRADIO MODERN WEB INTERFACE
# =====================================================================

# Apply custom CSS styling for modern visual aesthetics
custom_ui_theme = """
#main-wrapper {
    background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
    padding: 30px;
    border-radius: 18px;
}
.header-container {
    text-align: center;
    color: #ffffff;
    font-family: 'Inter', system-ui, sans-serif;
}
.action-button {
    background: linear-gradient(90deg, #00b4db 0%, #0083b0 100%) !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    border-radius: 10px !important;
    border: none !important;
    box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.3);
}
"""

with gr.Blocks(theme=gr.themes.Soft(), css=custom_ui_theme) as demo:
    with gr.Column(elem_id="main-wrapper"):
        gr.Markdown(
            """
            # 📖 AI Personal Storyteller 
           
            """,
            elem_classes=["header-container"]
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                input_topic = gr.Textbox(
                    label="🎯 Enter Your Story Topic",
                    placeholder="e.g., How photosynthesis works, The history of space exploration...",
                    lines=3
                )
                
                btn_submit = gr.Button("🚀 Generate Story & Audio", elem_classes=["action-button"])
                
            with gr.Column(scale=1):
                output_text = gr.Textbox(
                    label="📚 Generated English Text (Single Paragraph)",
                    lines=8,
                    interactive=False
                )
                
                output_audio = gr.Audio(
                    label="🎧 Audio Narration",
                    type="filepath",
                    autoplay=True
                )
                
        # Register click trigger event
        btn_submit.click(
            fn=storyteller_pipeline,
            inputs=[input_topic],
            outputs=[output_text, output_audio]
        )

# =====================================================================
# STEP 4: LAUNCH GRADIO APPLICATION
# =====================================================================
demo.launch(share=True, debug=True)
