from sklearn.pipeline import make_pipeline

num_pipeline = make_pipeline( SimpleImputer( strategy="median" )
                             , StandardScaler() )
