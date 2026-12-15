# Recommender

Related products for the product page. `model/recommender.pkl` is trained offline by the data team (version 3);
`serve.py` loads it at startup and serves `GET /related?product=<id>` on port 3100.
