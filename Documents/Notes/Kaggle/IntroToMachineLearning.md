---
tags:
  - kaggle
  - ai-ml
  - concept
course: Kaggle
---

# How Models Work

[[AI-Foundations|Machine learning]] uses patterns to make predictions. A simple model is a decision tree.  Capturing patterns from data is called fitting or training the model. The data used to fit/train the model is training data. After a model has been fitted/trained it can be given more data to make predictions. 

Example Decision Tree:

Toppings on Pizza:
No toppings  | Has Toppings
Cost less        | Cost More
## Improving the Model

The tree above has one factor to predict cost: if a pizza does or does not have toppings, but other factors such as size, number of toppings, and type of topping are not factored in. The decision above has one "split", by adding more splits more factors are captured and becomes a "deeper" tree. The bottom of a tree where a prediction is made is considered a "leaf". 

# Basic Data Exploration

## Using Pandas

Pandas is a primary tool used by data scientists for exploring and manipulating data. Pandas can be abbreviated as 'pd', and used in a [[Python|python program]] with:

```python
import pandas as pd
```

The most important part of the Pandas Library is the DataFrame. A DataFrame holds data similiar to a table in a SQL databse. 

```python
#save a filepath containing data to a variable
file_path = 'data.csv'
```

Related: [[IntroToProgramming]]
