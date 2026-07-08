from app.ml.model_loader import load_model

model = load_model()


def predict_crop(

    nitrogen,

    phosphorus,

    potassium,

    temperature,

    humidity,

    ph,

    rainfall

):

    prediction = model.predict([

        [

            nitrogen,

            phosphorus,

            potassium,

            temperature,

            humidity,

            ph,

            rainfall

        ]

    ])

    return prediction[0]
