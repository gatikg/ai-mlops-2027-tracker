# 20. The maths you need

Enough to follow a paper's main idea and answer interview questions. Learn it by coding it in NumPy.

## Linear algebra

- **Vector:** a list of numbers, or a point. **Matrix:** a table that transforms vectors
- **Shapes:** (m × n) times (n × p) gives (m × p). The inner sizes must match
- **Dot product:** how much two vectors point the same way, scaled by their lengths. **Cosine similarity** removes the lengths
- **Norms:** L2 is ordinary length, L1 is the sum of absolute values
- **Rank:** how many truly independent directions a matrix has. **LoRA** works because useful updates can have low rank
- **Eigenvectors:** directions a matrix only stretches. **SVD** splits any matrix into simple parts, and PCA uses it

**Where you meet it:** attention is `softmax(QKᵀ / √d) V`. Dividing by √d keeps the scores from growing with size, which would make softmax nearly all-or-nothing.

## Calculus

- **Derivative:** how much the output changes for a small change in input. **Gradient:** all of them together, pointing uphill. Training steps the other way
- **Chain rule:** multiply the derivatives along a path. That is backpropagation
- **Vanishing gradients:** many numbers below 1 multiplied together become almost nothing. Residual connections and normalisation help
- **Convex:** one lowest point, as in linear regression. Neural networks aren't convex, and usually work anyway

## Probability

- **Conditional probability and Bayes:** P(A|B) isn't P(B|A). Confusing them is the most common mistake
- **Expected value and variance:** the average outcome and its spread. For independent variables, variances add
- **Distributions:** Bernoulli (one yes/no), binomial (count of yeses), Poisson (events per interval), normal (sums of many small effects), exponential (waiting time), log-normal (incomes, delays)
- **Likelihood:** how well given parameters explain the data. Minimising squared error is maximum likelihood with normal noise. Cross-entropy is the same for classes

## Information

- **Entropy:** average surprise. **Cross-entropy:** the loss used for classification and language models
- **Perplexity:** `exp(cross-entropy)`, roughly how many equally likely next tokens the model is choosing between
- **KL divergence:** how one distribution differs from another. Not symmetric. Used in distillation and in DPO-style training

## Ten exercises, about 20 minutes each

1. Matrix multiply without NumPy
2. Cosine similarity, and top-5 search with one matrix product
3. Softmax that doesn't overflow
4. Linear regression by gradient descent, checked against the exact solution
5. Logistic regression from scratch
6. Bayes' rule for a medical test, then simulate it
7. Central limit theorem by simulation
8. PCA with SVD
9. One attention head
10. Cross-entropy and perplexity for a tiny model

If you can do 3, 4, 6 and 9 without notes, move on.
