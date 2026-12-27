import pandas as pd
from flask import Flask,jsonify,request


app = Flask(__name__)
df = pd.read_csv("data/cleaned_titanic.csv")

@app.get("/api/health")
def health():
  return jsonify({"status": "ok", "Rows": len(df)})

@app.get("/api/summary")
def summary():
  return jsonify ({ "rows": len(df),
  "columns": len(df.columns),
  "missing values": int(df.isna().sum().sum()),
  "overall_survival_rate": round(float(df["survived"].mean()),4)})

@app.route("/api/insights")
def insights():
    overall = df["survived"].mean()* 100
    by_sex = df.groupby("sex")["survived"].mean().to_dict()
    by_pclass = df.groupby("pclass")["survived"].mean().to_dict()
    by_age = df.groupby("age_labels")["survived"].mean().to_dict()
    by_family = df.groupby("family_size")["survived"].mean().to_dict()
    return jsonify({
         "overall_survival_rate": round(float(overall), 2),
         "survival_by_sex": by_sex,
         "survival_by_pclass": by_pclass,
         "age": by_age,
        "family_size": by_family
    })

@app.route("/api/passengers")
def passengers():
    result = df
    sex = request.args.get("sex")
    pclass = request.args.get("pclass", type=int)
    survived = request.args.get("survived", type=int)
    limit = min(request.args.get("limit", default=20, type=int), 100)

    if sex:
       if sex not in {"male", "female"}:
          return jsonify({"error": "sex  must be male or female"}), 400
       result = result[result["sex"]==sex]

    if pclass is not None:
       if pclass not in {1,2,3}:
          return jsonify({"error": "pclass must be 1,2 or 3"}), 400
       result = result[result["pclass"]==pclass]

    if survived is not None:
       if survived not in {0,1}:
           return jsonify({"error": "survived must be 0 or 1"}), 400
       result = result[result["survived"]==survived]

    return jsonify({"count": len(result),
                    "records": result.head(limit).to_dict("records")})


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "endpoint Not found"}), 404


app.run(port=5000)
