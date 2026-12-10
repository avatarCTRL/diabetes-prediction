
import gradio as gr
import requests

API = "http://127.0.0.1:8000"


def predict(
    pregnancies,
    glucose,
    blood_pressure,
    skin_thickness,
    insulin,
    bmi,
    diabetes_pedigree,
    age
):

    patient = {
        "pregnancies": int(pregnancies),
        "glucose": int(glucose),
        "blood_pressure": int(blood_pressure),
        "skin_thickness": int(skin_thickness),
        "insulin": int(insulin),
        "bmi": float(bmi),
        "diabetes_pedigree": float(diabetes_pedigree),
        "age": int(age)
    }

    try:
        res = requests.post(
            f"{API}/predict",
            json=patient,
            timeout=10
        )

        if res.status_code == 422:
            detail = res.json()["detail"][0]
            raise gr.Error(detail["msg"])

        res.raise_for_status()

        result = res.json()

        outcome = result["outcome"]
        probability = result["probability"]

        return (
            outcome,
            probability
        )

    except requests.exceptions.ConnectionError:
        raise gr.Error("Cannot connect to FastAPI. Please start the API.")

    except requests.exceptions.RequestException as e:
        raise gr.Error(f"API Error: {str(e)}")


with gr.Blocks(
    theme=gr.themes.Soft(),
    title="Diabetes Prediction"
) as demo:

    gr.Markdown("# 🩺 Diabetes Prediction")

    gr.Markdown(
        "Enter the patient's health information "
        "to predict the likelihood of diabetes."
    )

    with gr.Row():
        pregnancies = gr.Number(label="Pregnancies (0-17)", precision=0)
        glucose = gr.Number(label="Glucose Level (0-199)", precision=0)
        blood_pressure = gr.Number(label="Blood Pressure (Diastolic) (0-122)", precision=0)

    with gr.Row():
        skin_thickness = gr.Number(label="Skin Thickness (0-99)", precision=0)
        insulin = gr.Number(label="Insulin Level (0-846)", precision=0)
        bmi = gr.Number(label="BMI (0-64.1)")

    with gr.Row():
        diabetes_pedigree = gr.Number(
            label="Diabetes Pedigree Function (0.078–2.42)"
        )
        age = gr.Number(label="Age (1–100)", precision=0)

    predict_btn = gr.Button(
        "Predict Diabetes",
        variant="primary"
    )

    output = gr.Textbox(
        label="Prediction Result",
        interactive=False
    )

    confidence = gr.Slider(
        minimum=0,
        maximum=100,
        value=0,
        label="Predicted Probability (%)",
        interactive=False
    )

    predict_btn.click(
        fn=predict,
        inputs=[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            diabetes_pedigree,
            age
        ],
        outputs=[output, confidence]
    )

    gr.Markdown(
        "⚠️ **Disclaimer:** This prediction is for educational "
        "purposes only and is not a substitute for professional "
        "medical advice."
    )


demo.launch()
