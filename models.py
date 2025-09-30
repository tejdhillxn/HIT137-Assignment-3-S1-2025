#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'ml_models.py', 'from transformers import pipeline\n\n# Abstract class (Inheritance + Overriding)\nclass AbstractModel:\n    def run(self, filepath):\n        raise NotImplementedError("Subclasses must implement run()")\n\nclass Txt2Img(AbstractModel):\n    def __init__(self):\n        # Encapsulation (private attribute)\n        self.__model_id = "runwayml/stable-diffusion-v1-5"\n        self.pipe = pipeline("text-to-image", model=self.__model_id)\n\n    def run(self, filepath):\n        with open(filepath, "r") as file:\n            prompt = file.read()\n        result = self.pipe(prompt)\n        return f"[Generated Visual]: {result}"\n\nclass ImgClassifier(AbstractModel):\n    def __init__(self):\n        self.__model_id = "google/vit-base-patch16-224"\n        self.pipe = pipeline("image-classification", model=self.__model_id)\n\n    def run(self, filepath):\n        res = self.pipe(images=filepath)\n        return f"[Classification]: {res}"\n')

