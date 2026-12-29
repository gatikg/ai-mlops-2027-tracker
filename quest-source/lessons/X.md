## x1
status: Classic machine learning
title: kNN and naive Bayes
Two of the simplest models there are. **kNN** says "you're like your neighbours". **Naive Bayes** counts evidence, like a doctor weighing symptoms. Interviewers love them because each fits in one sentence, yet has a catch.

### How it works
**k-nearest neighbours (kNN)**
- It doesn't train. It stores every example
- For a new point it finds the *k* closest stored points. They vote for a class, or their average becomes the number
- Small *k* is jumpy and overfits. Large *k* is smooth and can miss detail. Choose it with cross-validation
- Distance is everything, so **scale the features**. Otherwise salary in rupees drowns age in years
- With hundreds of features, all points end up almost equally far apart. That's the **curse of dimensionality**

Vector search is the same idea at scale: find the nearest embeddings. The **approximate** indexes in the search level exist because comparing with every point is slow.

**Naive Bayes**
- It starts from how common each class is, then multiplies by how likely each clue is within that class:

`score(spam) = P(spam) × P("free" | spam) × P("winner" | spam) × …`

- **Naive** means it treats clues as independent once you know the class. That's rarely true, yet the *ranking* of classes is often still right
- A word never seen in a class would make the whole product zero. **Laplace smoothing** adds a small count to every word to prevent it
- Real code adds logarithms instead of multiplying, because hundreds of tiny numbers multiplied together round to zero

**Three kinds:** Multinomial for word counts, Bernoulli for yes/no features, Gaussian for numbers shaped like a bell curve.

### Do it
```python
from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
models = {
    "kNN, raw": KNeighborsClassifier(5),
    "kNN, scaled": make_pipeline(StandardScaler(), KNeighborsClassifier(5)),
    "naive Bayes": GaussianNB(),
}
for name, m in models.items():
    print(name, round(cross_val_score(m, X, y, cv=5).mean(), 2))
```
You should see about 0.69, 0.95 and 0.97. Scaling is the only change between the first two.

**Then build a spam filter:** `make_pipeline(CountVectorizer(), MultinomialNB(alpha=1.0))` on any labelled set of messages. Use it as the baseline before you pay for a language model.

### Traps
- Using kNN without scaling
- Fitting the scaler on all the data before splitting. Keep it inside the pipeline
- Trusting naive Bayes *probabilities*. Repeated clues are counted twice, so it's often far too sure
- Forgetting that kNN is cheap to train and expensive to use: every prediction searches the stored data

### Prove it
Q: Why is it called naive, and why does it still work?
A: It assumes the clues are independent within each class. The probabilities come out wrong, but the right class often still gets the highest score, and that's all a classifier needs.
Q: What happens to kNN as k grows?
A: The boundary gets smoother: less variance, more bias. When k equals the number of examples, it always predicts the most common class.

## x2
status: Classic machine learning
title: Support vector machines
Two groups of dots on paper. Many lines separate them. An **SVM** picks the one with the widest empty road between the groups, because a wide road leaves room for error.

### How it works
- **Margin:** the width of the road
- **Support vectors:** the few points at the edge of the road. Move any other point a little and the line stays the same
- **C** sets how much you mind mistakes. High C means a narrow road and few training errors, which can overfit. Low C means a wide road that tolerates some points on the wrong side
- **Hinge loss:** a point on the right side and outside the road costs nothing. The cost grows the further it goes the wrong way

**The kernel trick.** Some groups can't be split by a straight line, such as a ring around a dot. Add a new measure, such as distance from the centre, and a flat cut works. A **kernel** gives the result of comparing points in that richer space without ever building it.
- **Linear:** many features, such as text
- **RBF:** curved boundaries. `gamma` sets how far each point's influence reaches. High gamma draws tight islands around points and overfits

**Where it fits today:** small, clean datasets with many features. Training a kernel SVM slows sharply as rows grow, so trees usually win on big tables and neural networks win on images and text.

### Do it
```python
from sklearn.datasets import make_circles
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_circles(600, noise=0.12, factor=0.4, random_state=0)
Xa, Xb, ya, yb = train_test_split(X, y, random_state=0)

line = make_pipeline(StandardScaler(), SVC(kernel="linear")).fit(Xa, ya)
search = GridSearchCV(make_pipeline(StandardScaler(), SVC(kernel="rbf")),
                      {"svc__C": [0.1, 1, 10], "svc__gamma": [0.1, 1, 10]}, cv=5).fit(Xa, ya)

print("line", round(line.score(Xb, yb), 2), "curve", round(search.score(Xb, yb), 2))
print(search.best_params_, "support vectors:", search.best_estimator_[-1].n_support_.sum())
```
On rings, the straight line scores 0.61 and the curve 0.97.

### Traps
- Not scaling the features. The margin is a distance, so large units take over
- Tuning C without gamma. They work as a pair
- Reading the raw score as a probability. It's a distance from the line. Calibrate it if you need a probability
- Choosing a kernel SVM for a million rows. Use a linear one or a tree model

### Prove it
Q: What are support vectors?
A: The training points on or inside the margin. They alone decide where the boundary is. Remove any other point and the model doesn't change.
Q: Explain the kernel trick simply.
A: Some data can't be split by a flat cut, but could be after adding extra features. A kernel compares two points as if those features existed, without computing them, so it stays affordable.

## x3
status: Classic machine learning
title: DBSCAN and HDBSCAN
Look at city lights from a plane. You see towns because lights crowd together, whatever shape the town is, and lone farmhouses belong to none. **DBSCAN** groups points the same way.

### How it works
K-means has three limits: you must choose the number of groups, it likes round groups, and it forces every outlier into one. DBSCAN avoids all three with two settings:
- `eps`: how close counts as "near"
- `min_samples`: how many near points make a crowd

Then every point is one of three things:
- **Core:** has enough points nearby. Core points near each other join up, and the group spreads
- **Border:** near a core point, but not crowded itself
- **Noise:** neither. Labelled `-1`

**Choosing eps:** for each point, measure the distance to its k-th nearest neighbour, sort, and plot. The bend in the curve is a good start.

**The weakness:** one `eps` can't suit both a dense city and a loose village. **HDBSCAN** tries every density and keeps the groups that last longest. You mainly choose `min_cluster_size`. It's the usual first choice now.

**Where you'll meet it:** delivery hot spots on a map, unusual payments, and grouping support tickets by their embeddings.

### Do it
```python
from sklearn.cluster import DBSCAN, HDBSCAN, KMeans
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score

X, truth = make_moons(500, noise=0.06, random_state=0)
for name, m in {
    "k-means": KMeans(2, n_init=10, random_state=0),
    "DBSCAN": DBSCAN(eps=0.2, min_samples=5),
    "HDBSCAN": HDBSCAN(min_cluster_size=20, copy=True),
}.items():
    labels = m.fit_predict(X)
    print(name, round(adjusted_rand_score(truth, labels), 2), "noise:", (labels == -1).sum())
```
1.0 means perfect groups and 0 means random. Expect about 0.25 for k-means and 1.0 for the other two. K-means cuts straight through both moons.

**Then group real text:** embed 500 support messages, shrink them to about 10 dimensions with UMAP, run HDBSCAN, and read five messages from each group before naming it.

### Traps
- Running it on raw embeddings with hundreds of dimensions, where distances all look alike. Reduce them first
- Different units, such as metres and minutes, in one distance. Scale them
- Hiding the noise points. Report how many there are, because sometimes they're the finding
- Believing a group is real because an algorithm drew it

### Prove it
Q: When would you pick DBSCAN over k-means?
A: When groups have odd shapes, I don't know how many there are, or there are outliers I don't want forced into a group. K-means is still good for round groups and very large data.
Q: Why HDBSCAN over DBSCAN?
A: DBSCAN uses one distance for everything, so groups with different densities break it. HDBSCAN looks across densities and keeps the stable groups, with a setting that's easier to choose.

### Go deeper
skcluster: Pictures that compare every clustering method on the same shapes

## x4
status: Classic machine learning
title: Collaborative filtering
Two friends agree on ten films. One loves an eleventh, so you suggest it to the other. You never needed to know what the film was about. That's **collaborative filtering**: use what similar people did.

### How it works
Picture a huge table: people down the side, items across the top, mostly empty. The job is to guess the empty cells.

**1. Neighbour methods**
- **User to user:** find people like you, and suggest what they liked
- **Item to item:** find items liked by the same people. It's often steadier, because items change less than people do, and you can work it out overnight

**2. Matrix factorisation**
Give each person and each item a short list of numbers. A person's list says how much they like each hidden quality. An item's list says how much of it it has. Multiply and add them (a dot product) to get a predicted score.

`score = person · item + person's habit + item's popularity`

Nobody names the qualities. Training finds them by reducing the error on known cells.
- **SGD:** adjust the numbers one rating at a time
- **ALS:** fix the people, solve the items, then swap. Easy to spread over many machines, so Spark uses it

**Explicit or implicit?** Stars are explicit. Clicks, plays and purchases are implicit: far more of them, but an empty cell means "didn't see it" as often as "didn't like it". So treat clicks as *confidence*, not as a rating.

**The link to today:** a two-tower model is the same dot product, but neural networks make the two lists from features, so it can handle new people and items.

### Do it
Matrix factorisation from nothing:
```python
import numpy as np
rng = np.random.default_rng(0)
n_u, n_i, k = 200, 100, 4
true = rng.normal(size=(n_u, k)) @ rng.normal(size=(n_i, k)).T      # hidden tastes
seen = rng.random((n_u, n_i)) < 0.3                                 # 30% of cells known
test = seen & (rng.random((n_u, n_i)) < 0.2); train = seen & ~test

U, V = rng.normal(0, .1, (n_u, k)), rng.normal(0, .1, (n_i, k))
lam = 0.1
for _ in range(20):                                                 # ALS
    for u in range(n_u):
        A = V[train[u]]; U[u] = np.linalg.solve(A.T @ A + lam * np.eye(k), A.T @ true[u, train[u]])
    for i in range(n_i):
        A = U[train[:, i]]; V[i] = np.linalg.solve(A.T @ A + lam * np.eye(k), A.T @ true[train[:, i], i])

rmse = lambda p: np.sqrt(np.mean((p[test] - true[test]) ** 2))
print("guess the average:", round(rmse(np.full_like(true, true[train].mean())), 2))
print("factorisation:    ", round(rmse(U @ V.T), 2))
```
The error falls from 1.83 to 0.06. Real tastes are far noisier than this made-up table, so expect a much smaller win on real data.

**Then try MovieLens** and compare with "most popular" using recall@10.

### Traps
- Judging by rating error when the product shows a top 10. Use ranking measures such as nDCG@10
- Treating every empty cell as a dislike
- Forgetting **cold start**: a new item has no history, so it's never suggested. Mix in its content
- Only ever suggesting popular things

### Prove it
Q: Collaborative or content-based?
A: Collaborative uses behaviour, so it finds surprising matches but fails on new items. Content-based uses the item's features, so it handles new items but suggests more of the same. Most systems combine them.
Q: What does matrix factorisation learn?
A: A short vector for each person and each item, so that their dot product matches known behaviour. The dimensions are hidden tastes that nobody labelled.

## x5
status: Older language AI
title: Word2vec and the first word vectors
You can guess a word's meaning from the words around it. "I poured the ___ into a cup" could be tea or coffee, so those two must be similar. **Word2vec** (2013) turned that into numbers, and today's embeddings grew from it.

### How it works
**Before it:** one-hot vectors, with one slot per word. "Tea" and "coffee" were as different as "tea" and "tractor".

**Two ways to train:**
- **Skip-gram:** from the middle word, predict its neighbours. Better for rare words
- **CBOW:** from the neighbours, predict the middle word. Faster

**Negative sampling** makes it affordable. Rather than scoring the whole vocabulary, ask a yes/no question: is this a real pair, or a random one? Real pairs are pulled together, random ones pushed apart. The same pull-and-push trains modern embedding models, under the name **contrastive learning**.

**Relatives**
- **GloVe:** learns from counts of how often words appear together across all the text
- **fastText:** builds words from pieces of letters, so it can handle new words and typos

**The famous result:** king − man + woman lands near queen. Directions can carry meaning. They also carry bias from the text.

**The big limit:** one vector per word. "Bank" is the same by a river or on a high street. Transformers fixed that by making the vector depend on the sentence.

### Do it
Skip-gram with negative sampling, using only NumPy:
```python
import numpy as np
rng = np.random.default_rng(0)
drinks, tools = ["tea", "coffee", "juice"], ["hammer", "saw", "drill"]
text = []
for _ in range(3000):
    if rng.random() < .5: text.append(["drink", rng.choice(drinks), "from", "cup"])
    else: text.append(["use", rng.choice(tools), "on", "wood"])

vocab = sorted({w for s in text for w in s}); ix = {w: i for i, w in enumerate(vocab)}
W, C = rng.normal(0, .1, (len(vocab), 16)), np.zeros((len(vocab), 16))   # word and context tables
sig = lambda x: 1 / (1 + np.exp(-x))
for s in text:
    for a, w in enumerate(s):
        for b in range(max(0, a - 2), min(len(s), a + 3)):
            if a == b: continue
            ctx = np.r_[ix[s[b]], rng.integers(len(vocab), size=4)]      # 1 real, 4 random
            err = sig(C[ctx] @ W[ix[w]]) - np.array([1, 0, 0, 0, 0])
            grad = err @ C[ctx]
            C[ctx] -= .05 * np.outer(err, W[ix[w]]); W[ix[w]] -= .05 * grad

cos = lambda a, b: W[ix[a]] @ W[ix[b]] / np.linalg.norm(W[ix[a]]) / np.linalg.norm(W[ix[b]])
print("tea/coffee", round(cos("tea", "coffee"), 2), " tea/hammer", round(cos("tea", "hammer"), 2))
```
Nobody told it which words are drinks, yet tea sits beside coffee (1.0) and far from hammer (-0.36).

### Traps
- Averaging word vectors for a long document and expecting it to understand "not good"
- Using them for search in 2027. A modern embedding model is better, and just as easy to call
- Thinking close means the same. "Hot" and "cold" sit near each other, because they appear in the same places

### Prove it
Q: What's the difference between word2vec and a transformer's embeddings?
A: Word2vec gives each word one fixed vector. A transformer changes the vector to suit the sentence, so "bank" by a river differs from "bank" with money.
Q: Why use negative sampling?
A: Scoring every word in the vocabulary for each example is slow. Telling one real pair from a few random ones needs only a handful of updates, and gives useful vectors.

### Go deeper
w2vtf: Build it step by step, with a picture of the finished vectors

## x6
status: Generative models
title: Autoencoders and VAEs
Describe a photo to a friend in ten words, and have them draw it. If the drawing is close, your ten words held what mattered. An **autoencoder** trains both friends at once.

### How it works
- **Encoder:** squeezes the input into a few numbers, the **latent code**
- **Decoder:** rebuilds the input from the code
- **Loss:** how different the copy is from the original. No labels are needed

The squeeze is the point. With too much room, it can simply copy and learn nothing.

**What it's for**
- **Spotting the unusual:** train on normal data only. Odd items are rebuilt badly, so a large error is an alarm
- **Cleaning:** give it a noisy input and ask for the clean one, a **denoising** autoencoder
- **Shrinking data:** like PCA, but able to bend. With only linear layers it finds the same space as PCA

**Variational autoencoder (VAE)**
A plain autoencoder leaves gaps between its codes, so a random code decodes to rubbish. A VAE makes the space smooth so you can *generate*:
- The encoder gives a small cloud, a mean and a spread, not a single point. We sample from it
- An extra loss, the **KL term**, pulls every cloud towards a standard bell curve, so there are no gaps
- **Reparameterisation:** write the sample as `mean + spread × random noise`, so gradients can pass through the mean and spread

`loss = rebuilding error + β × KL`

**Why it still matters:** many image generators run diffusion inside a VAE's small latent space, not on pixels, because it's far cheaper.

### Do it
```python
import torch, torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.metrics import roc_auc_score
torch.manual_seed(0)
X, y = load_digits(return_X_y=True)
X = torch.tensor(X / 16, dtype=torch.float32)
normal = X[(y != 8)]; train, held = normal[:1200], normal[1200:]     # it never sees an 8
odd = X[y == 8]

net = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10),   # encoder
                    nn.ReLU(), nn.Linear(10, 32), nn.ReLU(), nn.Linear(32, 64))
opt = torch.optim.Adam(net.parameters(), 3e-3)
for _ in range(1500):
    loss = ((net(train) - train) ** 2).mean()
    opt.zero_grad(); loss.backward(); opt.step()

with torch.no_grad(): err = lambda d: ((net(d) - d) ** 2).mean(1)
with torch.no_grad(): a, b = err(held), err(odd)
print("error, normal:", round(a.mean().item(), 3), " unseen digit:", round(b.mean().item(), 3))
print("AUC:", round(roc_auc_score([0] * len(a) + [1] * len(b), torch.cat([a, b])), 2))
```
The digit it never met is rebuilt with twice the error: 0.051 against 0.025, for an AUC of 0.89. AUC 0.5 is a guess and 1 is perfect.

**The VAE part**, once your encoder returns `mu` and `logvar`:
```python
z = mu + torch.exp(0.5 * logvar) * torch.randn_like(mu)
kl = -0.5 * (1 + logvar - mu**2 - logvar.exp()).sum(1).mean()
```

### Traps
- Letting odd examples into the training data, so it learns to rebuild them too
- Choosing the alarm level by eye. Use a held-out set and the cost of a false alarm
- **Posterior collapse:** the KL term is so strong that the decoder ignores the code. Start β near 0 and raise it slowly
- Expecting sharp pictures from a simple VAE. It averages the possibilities, so they're blurry

### Prove it
Q: Autoencoder or VAE?
A: An autoencoder gives each input one point, which is good for compression and finding odd cases. A VAE gives a distribution and keeps the space smooth, so you can sample it to make new examples.
Q: How does an autoencoder find anomalies?
A: Train it only on normal data. It learns to rebuild normal patterns, so something unusual comes back with a large error. Set the threshold on held-out data.

## x7
status: Generative models
title: GANs
A forger paints fake notes. A detective tries to spot them. Each gets better because of the other, until the fakes pass. A **GAN** (generative adversarial network) is that contest between two neural networks.

### How it works
- **Generator:** turns random numbers into a fake example. It never sees real data directly
- **Discriminator:** gets real and fake examples and says which is which
- They take turns. The detective learns to tell them apart, then the forger learns to fool it, using the detective's own gradients as feedback

**At balance**, fakes look like real data and the detective can only guess: 50/50.

**Why they're hard to train**
- **Mode collapse:** the forger finds one fake that always works and makes only that
- **No clear finish:** the losses swing, and don't tell you if the pictures are good
- **A detective that's too good** gives the forger no useful feedback. **Wasserstein GANs** measure how far apart the two sets are, which keeps the feedback useful

**Names to know:** DCGAN (convolutions), conditional GAN (you choose the class), CycleGAN (horse to zebra without matched pairs), StyleGAN (faces).

**GAN or diffusion?** Diffusion took over for general image generation: steadier training and more variety. GANs make a picture in one pass, so they're still used where speed matters, such as sharpening images. The idea also lives on: some fast diffusion models add a GAN-style loss to need fewer steps.

### Do it
Teach one to copy a simple shape, two bumps, so you can check it with numbers. Then watch it fail, and fix it.
```python
import torch, torch.nn as nn
real = lambda n: torch.randn(n, 1) * .3 + torch.randint(0, 2, (n, 1)) * 4 - 2      # bumps at -2 and 2
mlp = lambda i: nn.Sequential(nn.Linear(i, 64), nn.LeakyReLU(.2), nn.Linear(64, 64), nn.LeakyReLU(.2), nn.Linear(64, 1))
bce = nn.BCEWithLogitsLoss()

def gan(group, steps=3000, n=256):
    torch.manual_seed(0)
    G, D = mlp(8), mlp(group)
    g = torch.optim.Adam(G.parameters(), 5e-4, betas=(.5, .9))
    d = torch.optim.Adam(D.parameters(), 1e-3, betas=(.5, .9))
    judge = lambda x: D(x.view(-1, group))                             # looks at `group` samples at once
    one, zero = torch.ones(n // group, 1), torch.zeros(n // group, 1)
    for _ in range(steps):
        fake = G(torch.randn(n, 8))
        loss_d = bce(judge(real(n)), one) + bce(judge(fake.detach()), zero)    # detective's turn
        d.zero_grad(); loss_d.backward(); d.step()
        loss_g = bce(judge(G(torch.randn(n, 8))), one)                         # forger's turn
        g.zero_grad(); loss_g.backward(); g.step()
    with torch.no_grad(): return (G(torch.randn(5000, 8)) < 0).float().mean().item()

for group in (1, 4): print("group of", group, "-> share in the left bump:", round(gan(group), 2))
```
Half the real data is in each bump. Judging one sample at a time, the forger puts **everything** in one bump: 0.0 on the left. That's mode collapse, and it happened with every seed I tried. Judging four at a time gives 0.5, because four fakes that all look alike give the game away.

### Traps
- Forgetting `.detach()`, so the detective's turn also changes the forger
- Watching the loss to judge quality. Look at samples, and use a measure such as FID, which compares real and fake sets
- Generating faces of real people. It's harmful and often against the law

### Prove it
Q: What is mode collapse?
A: The generator produces only a few kinds of output, because those already fool the discriminator. You spot it by checking variety, not the loss. Fixes include a Wasserstein loss and letting the discriminator judge several samples together.
Q: Why did diffusion replace GANs for most image work?
A: Diffusion trains with a steady, simple loss and covers more variety. GANs need two networks to stay balanced. The price is speed: diffusion takes several steps and a GAN takes one.

## x8
status: Deep learning
title: Vision transformers
Cut a photo into a grid of tiles, lay them in a row, and read them like words in a sentence. That's a **vision transformer (ViT)**. The transformer inside is the one you already know.

### How it works
1. **Patches:** cut a 224 × 224 picture into 16 × 16 tiles. 224 ÷ 16 = 14, so 14 × 14 = **196 tiles**
2. **Embed:** flatten each tile (16 × 16 × 3 colours = 768 numbers) and pass it through one linear layer
3. **Positions:** add a position vector, or the model wouldn't know which tile was where
4. **Attention:** each tile looks at every other tile, from the first layer
5. **Answer:** read it from a special class token, or from the average of all tiles

**CNN or ViT?**
- A CNN is born knowing that nearby pixels belong together and that a cat is a cat anywhere in the picture. So it learns from less data
- A ViT must learn that from examples. It needs lots of data, or a **pretrained** start, but then it often does better
- Attention cost grows with the *square* of the number of tiles. Double the width and height and you get 4 times the tiles and about 16 times the attention work

**Relatives**
- **Swin:** looks within small windows that shift, so big pictures stay affordable
- **DINO:** learns good picture features with no labels
- **CLIP and SigLIP:** train a picture model beside a text model, so pictures and captions share one space
- **Multimodal models** often use a ViT as the eyes, then hand its tiles to the language model as tokens. That's why a large image costs more

### Do it
A tiny ViT on 8 × 8 digits, cut into 2 × 2 tiles:
```python
import torch, torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
torch.manual_seed(0)
X, y = load_digits(return_X_y=True)
X = torch.tensor(X / 16, dtype=torch.float32).view(-1, 1, 8, 8); y = torch.tensor(y)
Xa, Xb, ya, yb = train_test_split(X, y, test_size=.25, random_state=0, stratify=y)

class ViT(nn.Module):
    def __init__(self, d=64):
        super().__init__()
        self.cut = nn.Conv2d(1, d, kernel_size=2, stride=2)            # cut and embed in one step
        self.pos = nn.Parameter(torch.randn(1, 16, d) * .02)           # 16 tiles
        layer = nn.TransformerEncoderLayer(d, 4, 128, dropout=.1, batch_first=True, norm_first=True)
        self.body = nn.TransformerEncoder(layer, 2, enable_nested_tensor=False)
        self.head = nn.Linear(d, 10)
    def forward(self, x):
        x = self.cut(x).flatten(2).transpose(1, 2) + self.pos          # (batch, 16, d)
        return self.head(self.body(x).mean(1))

m = ViT(); opt = torch.optim.AdamW(m.parameters(), 2e-3)
for epoch in range(30):
    for i in torch.randperm(len(Xa)).split(64):
        loss = nn.functional.cross_entropy(m(Xa[i]), ya[i]); opt.zero_grad(); loss.backward(); opt.step()
m.eval()
with torch.no_grad(): print("test accuracy:", round((m(Xb).argmax(1) == yb).float().mean().item(), 3))
```
It reaches about 95% on this tiny dataset. **Then break it:** remove `+ self.pos` and compare. Now it sees a bag of tiles with no order.

**For real work, don't train from nothing.** Load a pretrained ViT with Hugging Face, freeze the body, and train only the last layer first.

### Traps
- Training a ViT from nothing on a few thousand photos
- Changing the picture size without resizing the position vectors
- Using different resizing or colour scaling from the pretrained model. Load its own image processor

### Prove it
Q: How many tokens does a 224 × 224 image become with 16 × 16 patches?
A: 14 by 14, so 196, plus one if there's a class token.
Q: When would you still choose a CNN?
A: With little data, a small device, or a tight time limit. Its built-in assumptions help it learn from fewer examples, and small CNNs run very fast.

### Go deeper
hfvision: Hugging Face's free computer vision course, including vision transformers

## x9
status: Practical methods
title: Active learning
You have 100,000 unlabelled messages and money to label 1,000. Which 1,000? A good student asks about what confuses them, not what they already know. **Active learning** lets the model choose its own questions.

### How it works
A loop:
1. Label a small random set and train
2. Score the unlabelled pool
3. Choose the most useful examples
4. People label them. Add them, retrain, and repeat until the gain is too small to pay for

**How to choose**
- **Least sure:** the top probability is lowest
- **Margin:** the top two classes are almost tied. A good default
- **Entropy:** the doubt is spread over many classes
- **Committee:** several models disagree
- **Variety:** pick from different clusters, so you don't label 50 copies of one confusing message

Mix doubt *and* variety, and add a few random picks to catch what the model is wrongly sure about.

**With language models:** let one label the easy cases, send the unsure ones to a person, and measure both against a human-checked set. The same trick finds which production traces belong in your eval set.

### Do it
```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_digits(return_X_y=True); X = X / 16
def run(smart, seed, start=30, batch=10, rounds=17):
    pool_X, test_X, pool_y, test_y = train_test_split(X, y, test_size=.3, random_state=seed, stratify=y)
    rng = np.random.default_rng(seed)
    have = list(rng.choice(len(pool_X), start, replace=False))
    for r in range(rounds + 1):
        m = LogisticRegression(max_iter=2000).fit(pool_X[have], pool_y[have])
        if r == rounds: return m.score(test_X, test_y)
        left = np.setdiff1d(np.arange(len(pool_X)), have)
        p = np.sort(m.predict_proba(pool_X[left]), axis=1)
        pick = np.argsort(p[:, -1] - p[:, -2])[:batch] if smart else rng.choice(len(left), batch, replace=False)
        have += list(left[pick])

for name, smart in (("random", False), ("smallest margin", True)):
    print(name, round(np.mean([run(smart, s) for s in range(5)]), 3))
```
Both use 200 labels. Averaged over five runs, random picking scores 0.927 and smart picking 0.953. That's about a third fewer mistakes for the same money. Draw accuracy against labels bought: that chart is what a manager wants.

### Traps
- **Testing on the examples the model chose.** They're the hard ones, so they don't represent real life. Keep a separate random test set
- Picking only by doubt, which collects typos, outliers and bad labels
- Ignoring people's disagreement. If two people can't agree, more labels won't help. Fix the guide first
- Assuming it always wins. Compare with random picking, which is free and sometimes just as good

### Prove it
Q: How would you spend a small labelling budget?
A: Set aside a random test set, train on a small random batch, then label where the model is least sure while keeping variety. I'd plot the gain per batch against random picking, and stop when it flattens.
Q: What's the danger in uncertainty sampling?
A: It favours outliers and noise, and it skews the training data. Mixing in variety and random picks helps, and the test set must stay random.

## x10
status: Deep learning
title: Graph neural networks
You learn a lot about a person from their friends. Some data is all about connections: payments between accounts, atoms in a molecule, roads in a city. A **graph neural network (GNN)** learns from the thing *and* its links.

### How it works
- **Node:** a thing, with features. **Edge:** a link between two things
- **Message passing:** each node collects its neighbours' vectors, combines them (sum, mean or max), mixes in its own, and updates. Do it once and you know your friends. Do it twice and you know friends of friends

**What you can predict**
- **A node:** is this account a fraudster?
- **An edge:** will these two connect? This is also recommendation
- **A whole graph:** is this molecule poisonous?

**Names to know**
- **GCN:** averages neighbours, adjusted for how many links each has
- **GraphSAGE:** samples a few neighbours, so it works on huge graphs and on new nodes
- **GAT:** uses attention to decide which neighbours matter

**Why not go deep?** After many rounds, everyone has heard from everyone, and all nodes look the same. That's **over-smoothing**. Two or three layers are common.

**Is it worth it?** Try this first: make ordinary features from the graph, such as "number of links to known fraud", and give them to a tree model. It's cheaper to run and often close.

**Don't confuse it with GraphRAG**, which searches a knowledge graph to give a language model facts. No GNN is needed.

### Do it
A two-layer GCN in plain PyTorch. Each node's own features are weak clues, but linked nodes tend to share a class:
```python
import torch, torch.nn as nn
torch.manual_seed(0)
n = 600; y = torch.randint(0, 2, (n,))
X = torch.randn(n, 8); X[:, 0] += y * 0.8                              # a weak clue
same = y[:, None] == y[None]
A = (torch.rand(n, n) < torch.where(same, .02, .004)).float().triu(1); A = A + A.T   # links
A_hat = A + torch.eye(n); d = A_hat.sum(1) ** -.5
norm = d[:, None] * A_hat * d[None]                                    # adjust for number of links
train = torch.zeros(n, dtype=torch.bool); train[:100] = True

class Net(nn.Module):
    def __init__(self, graph):
        super().__init__(); self.g = graph; self.a, self.b = nn.Linear(8, 16), nn.Linear(16, 2)
    def forward(self, x):
        x = torch.relu(self.a(self.g @ x)); return self.b(self.g @ x)

for name, graph in (("without links", torch.eye(n)), ("with links", norm)):
    torch.manual_seed(0); m = Net(graph); opt = torch.optim.Adam(m.parameters(), .01, weight_decay=5e-3)
    for _ in range(100):
        loss = nn.functional.cross_entropy(m(X)[train], y[train]); opt.zero_grad(); loss.backward(); opt.step()
    print(name, round((m(X).argmax(1) == y)[~train].float().mean().item(), 2))
```
Same network, same features. Only the links differ, and accuracy goes from 0.56 to 0.87. For real graphs use **PyTorch Geometric**.

### Traps
- **Leaking through edges:** using links that appeared after the moment you're predicting. Split by time
- Adding layers to reach further, and making every node the same
- One node with a million links. Sample its neighbours
- Assuming links mean similarity. Fraudsters often connect to *normal* people

### Prove it
Q: Explain message passing.
A: Each node gathers its neighbours' vectors, combines them in a way that ignores order, and updates its own vector. Each layer reaches one step further.
Q: How would you use graphs for fraud?
A: Link accounts by shared devices, cards and addresses. Start with graph features in a tree model, then test a GraphSAGE model against it. Split by time so future links don't leak.

### Go deeper
gnn: An interactive introduction from Google researchers, best read with the diagrams

## x11
status: Privacy
title: Federated learning
Ten hospitals want one good model, but patient records can't leave the building. So the model travels, not the data. Each hospital trains it locally and sends back only what changed.

### How it works
**Federated averaging (FedAvg)**
1. A server sends the current model to some devices or sites
2. Each trains it for a while on its own data
3. Each sends back its updated weights, not its data
4. The server averages them, giving more weight to those with more data
5. Repeat for many rounds

**Two settings**
- **Cross-device:** millions of phones, such as keyboard suggestions. They drop out, and each has little data
- **Cross-silo:** a few banks or hospitals. They're reliable, with contracts between them

**What makes it hard**
- **Uneven data (non-IID):** each site sees different cases, so local models pull in different directions. **FedProx** adds a leash that stops them drifting far
- **Traffic:** sending weights many times is slow. Do more local work per round, or compress
- **Trust:** a bad participant can send poisoned updates

**It isn't private by itself.** Updates can leak clues about the training data. Real systems add:
- **Secure aggregation:** the server can only see the total, not each update
- **Differential privacy:** noise that hides any one person. It's the next bonus lesson

### Do it
Simulate five sites with NumPy, where each mostly sees one kind of case:
```python
import numpy as np
rng = np.random.default_rng(0)
w_true = np.array([2., -1., .5, 0., 1.])
def site(n, shift):
    X = rng.normal(size=(n, 5)); X[:, 0] += shift
    return X, (rng.random(n) < 1 / (1 + np.exp(-X @ w_true))).astype(float)
sites = [site(n, s) for n, s in zip([40, 80, 60, 200, 50], [-2, -1, 0, 1, 2])]
Xt, yt = site(5000, 0)

def train(w, X, y, steps, lr=.1):
    for _ in range(steps): w = w - lr * X.T @ (1 / (1 + np.exp(-X @ w)) - y) / len(y)
    return w
acc = lambda w: round(((Xt @ w > 0) == yt).mean(), 3)

alone = [acc(train(np.zeros(5), X, y, 500)) for X, y in sites]
w = np.zeros(5); sizes = np.array([len(y) for _, y in sites])
for _ in range(100):                                                   # 100 rounds, 5 local steps
    w = np.average([train(w, X, y, 5) for X, y in sites], axis=0, weights=sizes)
pooled = train(np.zeros(5), np.vstack([X for X, _ in sites]), np.concatenate([y for _, y in sites]), 500)
print("each alone:", *map(float, alone)); print("federated:", acc(w), " all data in one place:", acc(pooled))
```
Alone, the sites score 0.72 to 0.80. Together they reach 0.80 without sharing a record, the same as putting all the data in one place. Real sites differ far more than these, so expect a bigger gap.

**For real use**, look at Flower, an open-source framework that works with PyTorch.

### Traps
- Saying "the data never leaves, so it's private". Updates leak too
- Reporting only the average. Show the score for each site, because the smallest may do badly
- Using it when the data could simply be brought together with consent. That's simpler and usually better

### Prove it
Q: What's sent in federated learning?
A: Model weights or updates, never raw records. The server averages them, weighted by how much data each site has, and sends the new model back.
Q: Why isn't it enough for privacy?
A: Updates can reveal things about the training data. Add secure aggregation so the server sees only the total, and differential privacy so no one person can be picked out of it.

## x12
status: Privacy
title: Differential privacy
Ask a class "Have you ever cheated?" Each person secretly flips a coin: heads, tell the truth; tails, flip again and answer by that coin. No single "yes" proves anything, yet you can still work out the class total. That's **differential privacy**: useful facts about the group, and doubt about any one person.

### How it works
**The promise:** the result looks almost the same whether or not *you* are in the data. So nobody can learn much about you from it, whatever else they already know.

**Epsilon (ε)** says how close "almost" is. Small means more noise and more privacy. There's no universal safe value, so publish it.

**Adding noise to a number**
- **Sensitivity:** how much one person can change the answer. For a count, it's 1
- **Laplace mechanism:** add random noise of scale `sensitivity ÷ ε`

**The budget.** Every question spends some ε, and it adds up. Ask the same thing 100 times and average, and the noise washes away. So set a total and stop when it's spent.

**Where the noise goes**
- **Local:** on each person's device, before sending. Little trust needed, much more noise
- **Central:** a trusted party holds the data and adds noise to the answers. More accurate

**Training a model: DP-SGD**
1. Work out the gradient for each example separately
2. **Clip** each to a maximum size, so nobody has too much pull
3. Add noise to the sum, then take the step

The model can't memorise one person easily, but it loses some accuracy, most of all for small groups.

**Why not just remove names?** Because people can be found again by joining the data with another source, using a birth date and postcode.

### Do it
```python
import numpy as np
rng = np.random.default_rng(0)
has_illness = rng.random(10_000) < 0.12
true = has_illness.sum()
def private_count(eps): return true + rng.laplace(scale=1 / eps)      # one person changes a count by 1

for eps in (0.01, 0.1, 1):
    miss = np.mean([abs(private_count(eps) - true) for _ in range(2000)])
    print(f"epsilon {eps}: typically off by {miss:.1f} out of {true}")

# why a budget matters: ask 1,000 times and average
print("averaged attack is off by", round(abs(np.mean([private_count(0.1) for _ in range(1000)]) - true), 2))

# the coin-flip survey: P(yes) = 0.5 * truth + 0.25
says = np.where(rng.random(10_000) < .5, has_illness, rng.random(10_000) < .5)
print("survey estimate:", round((says.mean() - .25) / .5, 3), " truth:", round(has_illness.mean(), 3))
```
Look at three things: small epsilon means big errors, averaging 1,000 answers cancels the noise, and the coin-flip survey still lands near the truth (0.113 against 0.122).

**For real work use a tested library**, such as OpenDP for statistics or Opacus for PyTorch. Home-made noise can leak through rounding.

### Traps
- Quoting ε without saying what it covers: one query, one day or for ever, and one *record* or one *person*
- Allowing unlimited queries
- Using it on tiny groups. The noise hides the answer, which is the point
- Calling hashed or masked data "differentially private"

### Prove it
Q: What does epsilon mean?
A: It limits how much the result can change because of one person. Lower is more private and noisier. It adds up over queries, so you manage it as a budget.
Q: How does DP-SGD protect training data?
A: It clips each example's gradient so no one has too much influence, then adds noise before the update. The cost is some accuracy, and small groups usually lose most.

### Go deeper
nistdp: How to judge a privacy claim, from the US standards body
