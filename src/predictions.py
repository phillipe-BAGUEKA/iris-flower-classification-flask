import numpy as np

def return_prediction(model,scaler,sample_json):
    s_len = sample_json["sepal_length"]
    s_wid = sample_json["sepal_width"]
    p_len = sample_json["petal_length"]
    p_wid = sample_json["petal_width"]

    flower = [[s_len,s_wid,p_len,p_wid]]

    flower = scaler.transform(flower)

    classes = np.array(['setosa', 'versicolor', 'virginica'])

    class_ind = np.argmax(model.predict(flower),axis=-1)  

    # model.predict(flower) nous renvoies nos probabilite sous la forme [[p1,p2,p3]]
    # axis=-1 prend la valeur la plus grande sur la derniere dimension

    return str(classes[class_ind][0])
