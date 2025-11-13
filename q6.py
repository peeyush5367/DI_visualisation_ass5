from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_graphviz
import graphviz

# Load dataset
iris = load_iris()

# Train decision tree
clf = DecisionTreeClassifier(max_depth=3)
clf.fit(iris.data, iris.target)

# Export to DOT format
dot_data = export_graphviz(
    clf,
    out_file=None,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True,
    special_characters=True
)

# Create and render graph
graph = graphviz.Source(dot_data)
graph.render("decision_tree", format="png", view=True)
