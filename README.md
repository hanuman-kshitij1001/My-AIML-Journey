# My-AIML-Journey

> A public learning log: Python, data analysis, machine learning and deep learning, now heading towards LLM engineering.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green)

This repository holds the notebooks, scripts and notes I write while learning AI and ML. It is a learning log, not a production codebase: every topic has its own folder, and I try to re-implement the core idea before relying on a library.

My goal is to become an AI Engineer. The next phase is building LLM applications (API calls, tool calling, RAG) with FastAPI backends. See the [roadmap](#roadmap).

## Where I am

| Area | Status | Folder |
|---|---|---|
| Python fundamentals | Done | [01_Python](01_Python) |
| NumPy | Done | [02_Numpy](02_Numpy) |
| Pandas | Done | [03_Pandas](03_Pandas) |
| Matplotlib and Seaborn | Done | [04_Matplotlib](04_Matplotlib), [05_Plotting_Using_Seaborn](05_Plotting_Using_Seaborn) |
| Data gathering, assessing and cleaning | Done | [06_Data Gathering_Analysis](06_Data%20Gathering_Analysis), [07_Data_Assessing_and_Cleaning](07_Data_Assessing_and_Cleaning) |
| Exploratory data analysis | Done | [08_EDA](08_EDA) |
| Maths for ML | Done | [09_Maths](09_Maths) |
| Machine Learning | Done (88 topic folders) | [10_Machine-Learning](10_Machine-Learning) |
| Deep Learning | ANNs done, CNNs in progress (42 topic folders so far) | [11_Deep-Learning](11_Deep-Learning) |
| FastAPI | Fundamentals, in progress | [Learning_FastAPI_Concepts](Learning_FastAPI_Concepts) |
| LLM engineering | Starting | planned |

Scratch work and one-off experiments live in [Other_Activity](Other_Activity).

## Worth opening first

- **Algorithms written from scratch:**
  - [Simple Linear Regression Mathematical Formulation Coding from Scratch](10_Machine-Learning/51_Simple_Linear_Regression_Mathematical_Formulation_Coding_from_Scratch)
  - [Multiple Linear Regression Part2 Mathematical Formulation From Scratch](10_Machine-Learning/54_Multiple_Linear_Regression_Part2_Mathematical_Formulation_From_Scratch)
  - [Multiple Linear Regression Part3 Code From Scratch](10_Machine-Learning/55_Multiple_Linear_Regression_Part3_Code_From_Scratch)
  - [Gradient Descent From Scratch](10_Machine-Learning/57_Gradient_Descent_From_Scratch)
  - [Ridge Regression Part 2 - Mathematical Formulation & Code from scratch - Regularized Linear Models](10_Machine-Learning/64_Ridge%20Regression%20Part%202%20-%20Mathematical%20Formulation%20%26%20Code%20from%20scratch%20-%20Regularized%20Linear%20Models)
  - [LR part 5 - Gradient Descent & Code From Scratch](10_Machine-Learning/74_LR%20part%205%20-%20Gradient%20Descent%20%26%20Code%20From%20Scratch)
- **Hands-on notebooks:**
  - [End to End Toy Project](10_Machine-Learning/13_End_to_End_Toy_Project) - end-to-end toy project
  - [Customer churn predictor Using ANN](11_Deep-Learning/11_Customer_churn_predictor_Using_ANN) - customer churn predictor using ANN
  - [Handwritten Digit Classification using ANN](11_Deep-Learning/12_Handwritten%20Digit%20Classification%20using%20ANN) - handwritten digit classification using ANN
  - [Graduate Admission Prediction using ANN](11_Deep-Learning/13_Graduate%20Admission%20Prediction%20using%20ANN) - graduate admission prediction using ANN
  - [Gathering data from APIs](06_Data%20Gathering_Analysis/04_Gathering_data_from_APIs) - data from the TMDB API
  - [Web Scraping](06_Data%20Gathering_Analysis/05_Web_Scraping) - web scraping notes and notebook
- **Deep learning internals:**
  - Backpropagation: [Part 1](11_Deep-Learning/15_Backpropagation%20in%20Deep%20Learning%20Part_1), [Part 2](11_Deep-Learning/16_Backpropagation%20Part%202), [Part 3](11_Deep-Learning/17_Backpropagation%20Part%203)
  - Optimizers: [SGD with Momentum](11_Deep-Learning/34_SGD%20with%20Momentum%20Explained), [NAG](11_Deep-Learning/35_Nesterov%20Accelerated%20Gradient%20%28NAG%29%20Explained), [AdaGrad](11_Deep-Learning/36_AdaGrad%20Explained), [RMSProp](11_Deep-Learning/37_RMSProp%20Explained%20in%20Detail), [Adam](11_Deep-Learning/38_Adam%20Optimizer%20Explained)
  - Regularization and normalization: [Dropout Layer](11_Deep-Learning/24_Dropout%20Layer%20in%20Deep%20Learning), [Dropout Code Example](11_Deep-Learning/25_Dropout%20Layers%20in%20ANN_Code%20Example), [L1/L2 Regularization](11_Deep-Learning/26_Regularization%20in%20Deep%20Learning_L1_L2), [Batch Normalization](11_Deep-Learning/31_Batch_Normalization_DL)

<details>
<summary>Full topic list: Machine Learning</summary>

1. [End to End Toy Project](10_Machine-Learning/13_End_to_End_Toy_Project)
2. [How to Frame a ML Problem](10_Machine-Learning/14_How_to_Frame_a_ML_Problem) (notes pending)
3. [Working with CSV files](10_Machine-Learning/15_Working_with_CSV_files) (notes pending)
4. [Working with JSON SQL](10_Machine-Learning/16_Working_with_JSON_SQL) (notes pending)
5. [Fetching Data From an API](10_Machine-Learning/17_Fetching_Data_From_an_API)
6. [Fetching Data using Web Scraping](10_Machine-Learning/18_Fetching_Data_using_Web_Scraping)
7. [Understanding Your Data](10_Machine-Learning/19_Understanding_Your_Data)
8. [EDA using Univariate Analysis](10_Machine-Learning/20_EDA_using_Univariate_Analysis)
9. [EDA using Bivariate and Multivariate Analysis](10_Machine-Learning/21_EDA_using_Bivariate_and_Multivariate_Analysis)
10. [Pandas Profiling](10_Machine-Learning/22_Pandas_Profiling)
11. [What is Feature Engineering](10_Machine-Learning/23_What_is_Feature_Engineering)
12. [Feature Scaling Standardization](10_Machine-Learning/24_Feature_Scaling_Standardization)
13. [Feature Scaling Normalization](10_Machine-Learning/25_Feature_Scaling_Normalization)
14. [Encoding Categorical Data](10_Machine-Learning/26_Encoding_Categorical_Data)
15. [One Hot Encoding](10_Machine-Learning/27_One_Hot_Encoding)
16. [Column Transformer](10_Machine-Learning/28_Column_Transformer)
17. [Machine Learning Pipelines](10_Machine-Learning/29_Machine_Learning_Pipelines)
18. [Function Transformer](10_Machine-Learning/30_Function_Transformer)
19. [Power Transformer](10_Machine-Learning/31_Power_Transformer)
20. [Binning and Binarization](10_Machine-Learning/32_Binning_and_Binarization)
21. [Handling Mixed Variables](10_Machine-Learning/33_Handling_Mixed_Variables)
22. [Handling Date and Time Variables](10_Machine-Learning/34_Handling_Date_and_Time_Variables)
23. [Handling Missing Data Part1](10_Machine-Learning/35_Handling_Missing_Data_Part1)
24. [simple imputer numerical](10_Machine-Learning/36_simple_imputer_numerical)
25. [simple imputer categorical](10_Machine-Learning/37_simple_imputer_categorical)
26. [missing indicator random sample imputation](10_Machine-Learning/38_missing_indicator_random_sample_imputation)
27. [knn imputer](10_Machine-Learning/39_knn_imputer)
28. [iterative imputer mice](10_Machine-Learning/40_iterative_imputer_mice)
29. [what are outliers](10_Machine-Learning/41_what_are_outliers)
30. [outlier zscore](10_Machine-Learning/42_outlier_zscore)
31. [outlier iqr](10_Machine-Learning/43_outlier_iqr)
32. [outlier percentile winsorization](10_Machine-Learning/44_outlier_percentile_winsorization)
33. [feature construction splitting](10_Machine-Learning/45_feature_construction_splitting)
34. [curse of dimensionality](10_Machine-Learning/46_curse_of_dimensionality)
35. [pca part1 geometric intuition](10_Machine-Learning/47_pca_part1_geometric_intuition)
36. [PCA part2](10_Machine-Learning/48_PCA_part2_)
37. [PCA Part3 Code Example and Visualization](10_Machine-Learning/49_PCA_Part3_Code_Example_and_Visualization)
38. [Simple Linear Regression Code Intuition](10_Machine-Learning/50_Simple_Linear_Regression_Code_Intuition)
39. [Simple Linear Regression Mathematical Formulation Coding from Scratch](10_Machine-Learning/51_Simple_Linear_Regression_Mathematical_Formulation_Coding_from_Scratch)
40. [Regression Metrics MSE MAE RMSE R2 Score](10_Machine-Learning/52_Regression_Metrics_MSE_MAE_RMSE_R2_Score)
41. [Multiple Linear Regression Geometric Intuition and Code](10_Machine-Learning/53_Multiple_Linear_Regression_Geometric_Intuition_and_Code)
42. [Multiple Linear Regression Part2 Mathematical Formulation From Scratch](10_Machine-Learning/54_Multiple_Linear_Regression_Part2_Mathematical_Formulation_From_Scratch)
43. [Multiple Linear Regression Part3 Code From Scratch](10_Machine-Learning/55_Multiple_Linear_Regression_Part3_Code_From_Scratch)
44. [Assumptions of Linear Regression](10_Machine-Learning/56_Assumptions_of_Linear_Regression)
45. [Gradient Descent From Scratch](10_Machine-Learning/57_Gradient_Descent_From_Scratch)
46. [Batch Gradient Descent with Code Demo](10_Machine-Learning/58_Batch_Gradient_Descent_with_Code_Demo)
47. [Stochastic Gradient Descent](10_Machine-Learning/59_Stochastic_Gradient_Descent)
48. [Mini Batch Gradient Descent](10_Machine-Learning/60_Mini_Batch_Gradient_Descent)
49. [Polynomial Regression - Machine Learning](10_Machine-Learning/61_Polynomial%20Regression%20-%20Machine%20Learning)
50. [Bias Variance Trade-off - Overfitting and Underfitting in Machine Learning](10_Machine-Learning/62_Bias%20Variance%20Trade-off%20-%20Overfitting%20and%20Underfitting%20in%20Machine%20Learning)
51. [Ridge Regression Part 1 - Geometric Intuition and Code - Regularized Linear Models](10_Machine-Learning/63_Ridge%20Regression%20Part%201%20-%20Geometric%20Intuition%20and%20Code%20-%20Regularized%20Linear%20Models)
52. [Ridge Regression Part 2 - Mathematical Formulation & Code from scratch - Regularized Linear Models](10_Machine-Learning/64_Ridge%20Regression%20Part%202%20-%20Mathematical%20Formulation%20%26%20Code%20from%20scratch%20-%20Regularized%20Linear%20Models)
53. [Ridge Regression Part 3 - Gradient Descent - Regularized Linear Models](10_Machine-Learning/65_Ridge%20Regression%20Part%203%20-%20Gradient%20Descent%20-%20Regularized%20Linear%20Models)
54. [5 Key Points - Ridge Regression - Part 4 - Regularized Linear Models](10_Machine-Learning/66_5%20Key%20Points%20-%20Ridge%20Regression%20-%20Part%204%20-%20Regularized%20Linear%20Models)
55. [Lasso Regression - Intuition and Code Sample - Regularized Linear Models](10_Machine-Learning/67_Lasso%20Regression%20-%20Intuition%20and%20Code%20Sample%20-%20Regularized%20Linear%20Models)
56. [Why Lasso Regression creates sparsity](10_Machine-Learning/68_Why%20Lasso%20Regression%20creates%20sparsity)
57. [ElasticNet Regression - Intuition and Code Example - Regularized Linear Models](10_Machine-Learning/69_ElasticNet%20Regression%20-%20Intuition%20and%20Code%20Example%20-%20Regularized%20Linear%20Models)
58. [Logistic Regression Part 1 - Perceptron Trick](10_Machine-Learning/70_Logistic%20Regression%20Part%201%20-%20Perceptron%20Trick)
59. [Logistic Regression Part 2 - Perceptron Trick Code](10_Machine-Learning/71_Logistic%20Regression%20Part%202%20-%20Perceptron%20Trick%20Code)
60. [Logistic Regression Part 3 - Sigmoid Function - 100 Days of ML](10_Machine-Learning/72_Logistic%20Regression%20Part%203%20-%20Sigmoid%20Function%20-%20100%20Days%20of%20ML)
61. [LR Part 4 - Loss Function - Maximum Likelihood - Binary Cross Entropy](10_Machine-Learning/73_LR%20Part%204%20-%20Loss%20Function%20-%20Maximum%20Likelihood%20-%20Binary%20Cross%20Entropy)
62. [LR part 5 - Gradient Descent & Code From Scratch](10_Machine-Learning/74_LR%20part%205%20-%20Gradient%20Descent%20%26%20Code%20From%20Scratch)
63. [Accuracy and Confusion Matrix - Type 1 and Type 2 Errors - Classification Metrics Part 1](10_Machine-Learning/75_Accuracy%20and%20Confusion%20Matrix%20-%20Type%201%20and%20Type%202%20Errors%20-%20Classification%20Metrics%20Part%201)
64. [precision recall f1Score](10_Machine-Learning/76_precision_recall_f1Score_)
65. [ROC Curve in Machine Learning](10_Machine-Learning/77_ROC%20Curve%20in%20Machine%20Learning)
66. [Softmax Regression Multinomial LR LR Part 6](10_Machine-Learning/78_Softmax%20Regression_Multinomial%20LR_LR%20Part%206)
67. [K Nearest Neighbors](10_Machine-Learning/79_K%20Nearest%20Neighbors)
68. [Decision Tree](10_Machine-Learning/80_Decision_Tree)
69. [Ensemble Learning](10_Machine-Learning/81_Ensemble%20Learning)
70. [Random Forest](10_Machine-Learning/82_Random_Forest)
71. [Bias Variance Trade-Off in Random Forest](10_Machine-Learning/83_Bias%20Variance%20Trade-Off%20in%20Random%20Forest)
72. [Bagging Vs Random Forest](10_Machine-Learning/84_Bagging%20Vs%20Random%20Forest)
73. [Random Forest Hyper-parameters](10_Machine-Learning/85_Random%20Forest%20Hyper-parameters) (notes pending)
74. [HyperTune para Code Example](10_Machine-Learning/86_HyperTune_para_Code%20Example)
75. [OOB Score in RandomForest](10_Machine-Learning/87_OOB%20Score%20in%20RandomForest)
76. [Feature Importance using RF and DT](10_Machine-Learning/88_%20Feature%20Importance%20using%20RF%20and%20DT)
77. [how-AdaBoost ClassifierWorks](10_Machine-Learning/89-how-AdaBoost_ClassifierWorks_)
78. [AdaBoost step by Step process](10_Machine-Learning/90_AdaBoost_step_by_Step_process)
79. [AdaBoost Hyperparameters](10_Machine-Learning/91_AdaBoost%20Hyperparameters)
80. [BaggingVsBoosting Diff](10_Machine-Learning/92_BaggingVsBoosting_Diff)
81. [Gradient Boost](10_Machine-Learning/93_Gradient_Boost)
82. [GradientBoostRegMathBehind](10_Machine-Learning/94_GradientBoostRegMathBehind)
83. [GradientBoosting In Classification](10_Machine-Learning/95_GradientBoosting_In_Classification)
84. [XG Boost Start](10_Machine-Learning/96_XG_Boost_Start)
85. [XGBoost For Regression](10_Machine-Learning/97_XGBoost_For_Regression)
86. [XGBoost For Classification](10_Machine-Learning/98_XGBoost%20For%20Classification)
87. [The Maths Behind XGBoost](10_Machine-Learning/99_The%20Maths%20Behind%20XGBoost)
88. [Stacking and Blending Ensembles](10_Machine-Learning/100_Stacking%20and%20Blending%20Ensembles)
89. [K-Means Clustering Algorithm](10_Machine-Learning/101_K-Means%20Clustering%20Algorithm)
90. [K-MeansFromScratch via Python](10_Machine-Learning/102_K-MeansFromScratch_via_Python) (notes pending)
91. [Agglomerative Hierarchical Clustering](10_Machine-Learning/103_Agglomerative%20Hierarchical%20Clustering)
92. [DBSCAN Clustering Algorithms](10_Machine-Learning/104_DBSCAN%20Clustering%20Algorithms)
93. [Imbalanced Data in Machine Learning](10_Machine-Learning/105_Imbalanced%20Data%20in%20Machine%20Learning)
94. [Hyperparameter Tuning using Optuna](10_Machine-Learning/106_Hyperparameter%20Tuning%20using%20Optuna) (notes pending)

</details>

<details>
<summary>Full topic list: Deep Learning</summary>

1. [IntroAboutSyllabus](11_Deep-Learning/01_IntroAboutSyllabus_)
2. [DeepLearningIntroduce](11_Deep-Learning/02_DeepLearningIntroduce)
3. [Types Of NeuralNetworks](11_Deep-Learning/03_Types_Of_NeuralNetworks)
4. [Perceptron](11_Deep-Learning/04_Perceptron)
5. [perceptron trick](11_Deep-Learning/05_perceptron_trick)
6. [Perceptron Loss Function](11_Deep-Learning/06_Perceptron%20Loss%20Function)
7. [Problem with perceptron](11_Deep-Learning/07_Problem_with_perceptron)
8. [MLP Notation](11_Deep-Learning/08_MLP%20Notation)
9. [Multi Layer Perceptron MLP Intuition](11_Deep-Learning/09_Multi%20Layer%20Perceptron_MLP%20Intuition)
10. [Forward Propagation](11_Deep-Learning/10_Forward%20Propagation)
11. [Customer churn predictor Using ANN](11_Deep-Learning/11_Customer_churn_predictor_Using_ANN)
12. [Handwritten Digit Classification using ANN](11_Deep-Learning/12_Handwritten%20Digit%20Classification%20using%20ANN)
13. [Graduate Admission Prediction using ANN](11_Deep-Learning/13_Graduate%20Admission%20Prediction%20using%20ANN)
14. [Loss Functions in Deep Learning](11_Deep-Learning/14_Loss%20Functions%20in%20Deep%20Learning)
15. [Backpropagation in Deep Learning Part 1](11_Deep-Learning/15_Backpropagation%20in%20Deep%20Learning%20Part_1)
16. [Backpropagation Part 2](11_Deep-Learning/16_Backpropagation%20Part%202)
17. [Backpropagation Part 3](11_Deep-Learning/17_Backpropagation%20Part%203)
18. [Vanishing Gradient Problem in ANN](11_Deep-Learning/18_Vanishing%20Gradient%20Problem%20in%20ANN)
19. [MLP Memoization](11_Deep-Learning/19_MLP%20Memoization)
20. [Gradient Descent in Neural Networks](11_Deep-Learning/20_Gradient%20Descent%20in%20Neural%20Networks)
21. [Performance Enhance of NN how](11_Deep-Learning/21_Performance_Enhance_of_NN_how)
22. [Early Stopping In Neural Networks](11_Deep-Learning/22_Early%20Stopping%20In%20Neural%20Networks)
23. [Data Scaling in Neural Network](11_Deep-Learning/23_Data%20Scaling%20in%20Neural%20Network)
24. [Dropout Layer in Deep Learning](11_Deep-Learning/24_Dropout%20Layer%20in%20Deep%20Learning)
25. [Dropout Layers in ANN Code Example](11_Deep-Learning/25_Dropout%20Layers%20in%20ANN_Code%20Example)
26. [Regularization in Deep Learning L1 L2](11_Deep-Learning/26_Regularization%20in%20Deep%20Learning_L1_L2)
27. [Activation Functions in Deep Learning](11_Deep-Learning/27_Activation%20Functions%20in%20Deep%20Learning)
28. [Relu Variants Explained](11_Deep-Learning/28_Relu%20Variants%20Explained)
29. [Weight Initialization Techniques](11_Deep-Learning/29_Weight%20Initialization%20Techniques)
30. [Xavier OR Glorot And He Weight Initialization](11_Deep-Learning/30_Xavier_OR_Glorot_And_He_Weight_Initialization)
31. [Batch Normalization DL](11_Deep-Learning/31_Batch_Normalization_DL)
32. [Optimizers in Deep Learning](11_Deep-Learning/32_Optimizers%20in%20Deep%20Learning)
33. [Exponentially Weighted Moving Average or Exponential Weighted Average](11_Deep-Learning/33_Exponentially%20Weighted%20Moving%20Average%20or%20Exponential%20Weighted%20Average)
34. [SGD with Momentum Explained](11_Deep-Learning/34_SGD%20with%20Momentum%20Explained)
35. [Nesterov Accelerated Gradient (NAG) Explained](11_Deep-Learning/35_Nesterov%20Accelerated%20Gradient%20%28NAG%29%20Explained)
36. [AdaGrad Explained](11_Deep-Learning/36_AdaGrad%20Explained)
37. [RMSProp Explained in Detail](11_Deep-Learning/37_RMSProp%20Explained%20in%20Detail)
38. [Adam Optimizer Explained](11_Deep-Learning/38_Adam%20Optimizer%20Explained)
39. [Keras Tuner Hyperparameter Tuning a Neural Network](11_Deep-Learning/39_Keras%20Tuner_Hyperparameter%20Tuning%20a%20Neural%20Network)
40. [Convolutional Neural Network (CNN)](11_Deep-Learning/40_Convolutional%20Neural%20Network%20%28CNN%29)
41. [CNN Vs Visual Cortex](11_Deep-Learning/41_CNN%20Vs%20Visual%20Cortex)
42. [CNN Part 3 Convolution Operation](11_Deep-Learning/42_CNN%20Part%203_Convolution%20Operation)

</details>

## Tech stack

Python, Jupyter, NumPy, Pandas, Matplotlib, Seaborn, Plotly, SciPy, scikit-learn, statsmodels, mlxtend, XGBoost, TensorFlow/Keras, Keras Tuner, FastAPI, Pydantic.

## Getting started

Python 3.12 is recommended (some pinned packages do not support 3.14 yet).

```bash
git clone https://github.com/hanuman-kshitij1001/My-AIML-Journey.git
cd My-AIML-Journey
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt        # foundations and classic ML
pip install -r requirements-dl.txt     # deep learning (also installs requirements.txt)
pip install -r requirements-api.txt    # FastAPI notes
pip install -r requirements-profiling.txt  # only in a separate venv (see notes)
jupyter notebook
```

Notes:
- `ydata-profiling` (used only in `10_Machine-Learning/22_Pandas_Profiling`) is not in `requirements.txt` because it needs matplotlib 3.10 or older while `mlxtend` needs a newer one; install it in a separate virtual environment from `requirements-profiling.txt`.
- The `graphviz` Python package needs the Graphviz system binary installed.
- PyTorch is only used in `Other_Activity/01_CheckingForGPU.ipynb`; install it separately from pytorch.org to match your CUDA version.
- Notebooks that call the TMDB API contain a `YOUR_TMDB_API_KEY` placeholder, and the script `02_Connect_with_api_.py` reads the key from the `TMDB_API_KEY` environment variable.
- Notebooks keep their saved outputs and pasted images, so a clone is about 360 MB.

## Roadmap

- [x] Python, NumPy, Pandas, visualization, data cleaning, EDA, maths for ML
- [x] Classical machine learning: regression, classification, ensembles, clustering, imbalanced data, hyperparameter tuning
- [x] Artificial neural networks: backpropagation, optimizers, regularization
- [ ] Convolutional neural networks (in progress)
- [ ] LLM fundamentals: tokenization, embeddings, attention, transformers (planned)
- [ ] A small GPT built from scratch in PyTorch (planned)
- [ ] LLM applications: API calls, streaming, structured outputs, tool calling (planned)
- [ ] Projects: an ML model served with FastAPI and Docker; a "chat with your PDF" RAG app (planned)

## How I learn

| Principle | What it means here |
|---|---|
| Consistency over intensity | Small daily progress beats occasional long sessions |
| Understand, don't memorize | I implement the idea from scratch before using the library shortcut |
| Document everything | If it is not written down, it did not really get learned |
| Iterate publicly | Rough drafts and mistakes stay visible |

## License

MIT. See [LICENSE](LICENSE).

Author: Kshitij Tiwari ([@hanuman-kshitij1001](https://github.com/hanuman-kshitij1001))
