# Event records, prediction and physical return

The parent [predictive quotient](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/studies/dynamics/docs/predictive-quotient.md) asks which states give the same future under a specified protocol. Here the protocol also changes the index of the observations. An update may leave no symbol. The [model and encoding](methods.md) fix the law, the trigger and the meaning of time in the experiment.

## 1. Which questions have an answer?

Fix a set of candidates H, a deterministic record map O and a possible record y. The candidates compatible with y form a fiber C(y). A target Q can be recovered exactly for this record if and only if it is constant on C(y).

**Proof.** Any function of the record has just one value on the fiber. Conversely, if Q is constant there, evaluation at any compatible candidate gives that value. An empty fiber indicates model or measurement failure. A distinguishing protocol must split the fiber along the distinctions Q requires. This statement is relative to the chosen candidates. It is not a guarantee of an efficient inference procedure.

In a stochastic experiment equality of distributions is different from obtaining the same finite sample. A measurement can carry information even when no single reading gives certainty. None of the exact fractions below estimates prediction accuracy from a noisy training set.

## 2. The event map and the two periods

Let F be a permutation of a finite set. On each cycle meeting a trigger set E, order the marked states by first return. Their union defines a permutation G of E. For each e in E, let g(e) be the number of F updates since the preceding marked state. If the G-cycle has length m and the F-cycle has length T, then

```math
T=\sum_{j=0}^{m-1} g(G^j e).
```

**Proof.** The consecutive arcs between marks partition one circuit, even if there is only one mark. Cycles with no mark have no sampled phase and are excluded. An observed event word has primitive period p dividing m, since the cyclic stabilizer of a periodic word is a subgroup. It need not divide T. Case A has p = 4 and T = 6. A statement about period compression for uniformly sampled observations cannot be carried over by simply changing units.

In a periodic event stream, agreement on the entire past through the present is equivalent to agreement on the future beginning at the present. For any two event histories shift by a common multiple of their event periods into the known half. This argument fails for a transient prefix. It explains why the history refinement and primitive-word methods can independently calculate the same partition.

## 3. Stabilization is a certificate

Write P for the predecessor on E and a for the recorded symbol. Partition by the last r observations, ending now. To go from r to r+1, use the pair consisting of the current symbol and the r-class of the predecessor. The partitions refine monotonically. If the number of classes stays fixed, the partition is unchanged. Its predecessor relation is then well-defined on classes, so no longer past can split them. Finite size guarantees termination. Section 2 supplies the extra step needed to conclude equality of all future symbols.

The certificate in [memory_witness.csv](data/memory_witness.csv) records event entries 2041 and 15835. The same suffix of 87 changed values permits successors 0 and 6. Exhaustive refinement gives a unique successor on each class of 88-reading histories. Together these prove exactly 88 readings are sufficient and sometimes necessary for one-site, fixed-window, zero-error prediction in this sector. No assertion is made about minimum automaton size, average synchronization time or records from other sectors.

## 4. An information ceiling independent of waiting time

Exchange sites 1 and 2 while keeping site 0 fixed. Denote this reflection by R. Equal neighbor couplings and the periodic three-site topology imply FR = RF. Also the site-0 trigger, its values, its raw update history and any timing derived from it are invariant under R. Every entry e and its reflection therefore yield identical records for all such passive protocols. Unique identification requires Re = e.

**Counting proof.** At site 0 choose two distinct successive angles in 8 × 7 ways. At a fixed point of the reflection the two other angles must agree within each time slice. They have 8 × 8 choices across the two slices. Thus at most 3,584 of 229,376 entries, exactly 1/64, can be uniquely identified. A calibrated, asymmetric intervention could break the symmetry. So could observing a named neighbor. The physical period is invariant under R, so unresolved reflection alone cannot explain uncertainty about T.

Under the uniform entry distribution, the reflection orbit has two members for 63/64 of entries. At least 63/64 = 0.984375 bits of state uncertainty therefore remain even if the orbit is completely known. The one-site record leaves about 1.898 bits, of which about 0.914 bits remain after treating reflection partners as one candidate. This separates the guaranteed symmetry ambiguity from other losses.

## 5. Bits, correct guesses and unique answers

Let N be the event count and B range over the record classes. Uniform entries imply a uniform conditional state within each B. Directly from the Shannon definition,

```math
H(X\mid Y)=N^{-1}\sum_B |B|\log_2 |B|,\qquad
P_{\rm best}(X\mid Y)=\frac{\#\{B\}}{N}.
```

The second formula is the expected success of a maximum-posterior guess. One possible state per class can be chosen correctly. By contrast, certainty counts only singleton classes. For any deterministic target Z, including the next event value, use the chain rule to obtain H(Z | Y) = H(X | Y) − H(X | Y,Z). The [entropy curve](data/information.csv) computes this directly. The full state starts with log₂(229,376) ≈ 17.807 bits under the declared prior. At 88 site-0 readings the next-symbol uncertainty is zero but state uncertainty stays positive.

A finite mixture of periodic event orbits has zero asymptotic entropy rate. Hidden state entropy, finite-history uncertainty in the next symbol, and entropy rate are different quantities. No positive intrinsic randomness follows from the hidden bits.

## 6. What stops generalization?

Adding more readings cannot recover a distinction erased by every permitted protocol. Adding a protocol refines or preserves classes when its readings supplement the old ones. Comparing unrelated sensors requires a common entry set. Timing controls here store an interval flag or count at **every** change and therefore consume timing information. They are not timestamp-free clocks. Silent cycles, missed triggers, unknown dynamics, noisy sampling, nonuniform selection and causal access limits all change the question.
