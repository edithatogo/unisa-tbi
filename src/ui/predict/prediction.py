from os import listdir, path, sep
import pickle
import re
import pandas as pd
from flask_wtf import FlaskForm
from wtforms import FormField
from ..forms.caseForm import CaseForm
from ui.api.model_management import ARTIFACTS_DIR
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
import io
import matplotlib as plt

from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

class Prediction:
    
    model_file: None
    pipeline: None
    df: None
    result: None

    def __init__(self, model, caseform: CaseForm):

        # Validate model identifier and resolve strictly from ARTIFACTS_DIR listing
        if not isinstance(model, str) or model.startswith(".") or not re.fullmatch(r"[A-Za-z0-9._-]+", model):
            raise ValueError("Invalid model name.")
        base_dir = path.normpath(path.realpath(ARTIFACTS_DIR))
        matched = next((name for name in listdir(base_dir) if name == f"{model}.pkl"), None)
        if matched is None:
            raise FileNotFoundError(f"Model not found: {model}")
        candidate = path.normpath(path.realpath(path.join(base_dir, matched)))
        if not candidate.startswith(base_dir + sep):
            raise ValueError("Invalid model path.")
        self.model_file = candidate
        with open(self.model_file, 'rb') as fh:
            self.pipeline = pickle.load(fh)

        # create the inputs
        self.df = self._load_features_from_caseform(caseform)

        # call the model
        self.call_model()
    
    def call_model(self):
        """ Call the model """
        result = self.pipeline.predict(self.df)
        self.result = int(result[0])

    def _load_features_from_caseform(self, caseform: CaseForm):

        df = self.pipeline.input_features

        # we need to unwrap the FormField (subforms)
        data = caseform.data
        fieldForms = [field for field in caseform if isinstance(field, FormField)]
        for fieldForm in fieldForms:
            data = {**data, **fieldForm.data}

        try:
            for col in df:
                if col in data.keys():
                    # need to change false to zeros
                    if data[col] == False:
                        df[col] = [0]
                    else:
                        df[col] = [data[col]]
        except Exception as e:
            raise e

        return df

    def feature_importance(self):
        plt.use('agg')
        feat_importances = None
        clf = self.pipeline.steps[-1][1]

        # see if the classifier has a feature importance attribute
        if hasattr(clf, 'feature_importances_'):
            importances = clf.feature_importances_
            
            # and then figure out indices and names

            # sklearn Decision Tree
            if isinstance(clf, DecisionTreeClassifier) or len(self.pipeline.steps) < 3:
                names = self.pipeline.input_features.columns

            # XGBoost 
            if isinstance(clf, XGBClassifier):
                # with feature selection step
                if len(self.pipeline.steps) > 2:
                    names = self.pipeline.input_features.columns[self.pipeline.steps[-2][1].get_support()]

            # create the series
            feat_importances = pd.Series(importances, index=names)
            feat_importances = feat_importances.nlargest(10)
            feat_importances.sort_values(ascending=True, inplace=True)
        
        fig = Figure()
        ax = fig.add_subplot(1,1,1)

        feat_importances.plot.barh(ax=ax)
        
        # create output stream
        output = io.BytesIO()

        # "print" as PNG to the output stream
        FigureCanvasAgg(fig).print_png(output)

        # need to rewind the stream
        output.seek(0)

        return output
  