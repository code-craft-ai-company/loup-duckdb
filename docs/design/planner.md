# Planner trees

How bound expressions and logical operators are built, walked and rewritten (E07.1). Upstream:
`src/include/duckdb/planner/expression.hpp`, `expression_iterator.hpp`, `logical_operator.hpp`,
`logical_operator_visitor.hpp`.

## Classes

A class for each class of upstream, under `Expression` (`source/planner/expression.loup`) and `LogicalOperator`
(`source/planner/logical_operator.loup`). Fields that every node has are in the base class. A node holds its children;
nothing below holds a node above it, and a node names tables by their numbers (`ColumnBinding`), so trees have no
cycles and reference counting frees them. The children of a CASE are two lists, `whens` and `thens`, instead of a list
of pairs.

A branch on the kind of a node compares `exprClass` or `operatorType` and casts (`e as BoundCastExpression`), as
upstream's `Cast<T>` does. Behaviour that upstream has as a virtual method is a method here. What upstream has as a
`switch` over all classes in another module (the visitor, the serializer) stays such a switch where it needs modules
that the classes may not import.

## Children by number

Upstream walks over children with a function that gets a reference to the pointer, and so may put something else there.
Loup has no references to fields, and closures that hold objects leak natively. So a class says how many children it
has and gives and takes them by number:

- `childCount()`, `childAt(i)`, `setChild(i, child)` of `Expression`: the order of `EnumerateChildren`;
- `children` of `LogicalOperator` for the operators below, and `expressionCount()`, `expressionAt(i)`,
  `setExpression(i, expression)` for the expressions it holds: the order of `EnumerateExpressions`.

A missing optional part (the filter of an aggregate) has no number. A class that upstream refuses to enumerate keeps
the methods of the base class, which throw the same error.

## Rewriting

A function that may replace a node takes it and returns what belongs in its place, often the node itself; whoever
holds the node stores the answer: `e.setChild(i, changed(e.childAt(i)))`. That stands for every
`unique_ptr<Expression> &` of upstream. When children are replaced while they are walked, the answer is stored
even if it is the same object.

`source/planner/expression_iterator.loup` has the walks of `ExpressionIterator`. Instead of a function they take an
object: `ExpressionAction.apply(e)` to look, `ExpressionChange.apply(e)` to replace. What the function of upstream
captures are fields of that object. Code that needs one walk of its own writes the loop over the children, which is
shorter than a class.

`LogicalOperatorVisitor` has one method `visitReplace` for all classes of expressions; a subclass looks at the class
itself. Where upstream returns null, to go on with the children, it returns `super.visitReplace(expression)`. The
visitor also moves the projection map of an operator when the columns of its child have changed places.

## Copies, equality, hashes

`copy()` copies the tree. Types and values are never changed after they were made and are shared, and so is the data of
a parameter, which is the point of it. `equals` compares class, type and return type, then `equalTo` of the class.

`hash()` is upstream's number, because maps over expressions decide the order of what the user sees (the order that
common expressions are taken out in, for one). Such maps go through `source/common/unordered_order.loup`.

## Serialization

One module for each direction holds all classes, as for the parser (`serialization.md`):
`source/storage/serialization/serialize_expression.loup` and `deserialize_expression.loup`. The reader keeps the data
of the parameters by name, so two places of `$1` share it again.

A plan is copied through its serialized form, as upstream (`copyPlan`), so what cannot be serialized cannot be copied.
`deepCopyPlan` also gives the copy table numbers of its own.

## Operators

`columnBindings()` and `resolveTypes()` say what an operator returns; `resolveOperatorTypes()` asks the children first
and keeps the answer in `types`. `ownCount()`, `ownAt(i)` and `setOwn(i, expression)` are the expressions that a class
has in fields of its own; those in `expressions` follow them.

## Tests

`tests/unit/planner/*.tsv` hold trees that the reference serialized, as hexadecimal digits, with what it says about
them. The test reads them, asks the same questions and writes the same bytes: this covers classes and serializers
without needing a binder.

## Native code

- An expression that a method returns in an `Option` stays behind once. The reader returns `Expression` and throws where
  one is missing.
- A type made in the arguments of `super(…)` stays behind: bind it to a `let` first.
- Do not make a list or object that one branch does not need, `let left = …; if (…) { return right; }`: it stays
  behind. Decide first, then make it.
- A loop over a list of expressions that is left with `return` keeps the one it was at: loop over the places.
