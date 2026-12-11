```{index} Static indeterminate structures; Exam assignment
```
```{index} Continuum mechanics; Exam assignment
```

(exam2)=
# Exam Wednesday

Today you'll make the second exam assignment covering Statically indeterminate structures including its prerequisites and/or the first exam assignment covering Continuum mechanics including its prerequisites. For more information about the exam see [the assessment information in course information](exam-general)

## Exam assignment 2 Statically indeterminate structures

Your own submission and its grading can be found here: [<img height="12px" src="../../figures/ANS.svg" alt="ANS" class="no-zoomies"> exam assignment Statically indeterminate structures 1](https://ans.app/universities/1/courses/714632/assignments/2012149/go_to). The exam assignment was provided as follows:

Given is the following structure:

```{figure} ./intro_data/constructie1.svg
:align: center
:figclass: sticky-margin
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

:::::{Admonition} Exercise
:class: exercise

Determine the degree of internal statical indeterminacy.

:::::

::::::{admonition} Solution
:class: solution, dropdown

The structure is closed, so the internal degree of static indeterminacy is not equal to the external degree.

:::::{grid}
:class-container: center-grid

::::{grid-item}
:columns: auto

```{figure} ./intro_data/stat_bepaald.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

::::

::::{grid-item}
:columns: auto

```{figure} ./intro_data/stat_bepaald2.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::
:::::

There are $3 + 3 + 3 + 3 + 1 + 3 + 3 + 2 + 1 + 2 = 24$ unknowns and $3 + 3 + 3 + 2 + 3 + 3 + + 3 + 1= 21$ equilibrium equations, so the structure is statically indeterminate to the third degree internally.

::::::

```{hide-sticky-margin}
```

Given the following structures:

:::::{grid}
:class-container: center-grid

::::{grid-item-card} Structure 1
:columns: auto

```{figure} ./intro_data/mechanism_1.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 2
:columns: auto

```{figure} ./intro_data/mechanism_2.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 3
:columns: auto

```{figure} ./intro_data/mechanism_3.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 4
:columns: auto

```{figure} ./intro_data/mechanism_4.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 5
:columns: auto

```{figure} ./intro_data/mechanism_5.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::
:::::

:::::{exercise}
:nonumber: true

Which of these is/are (a) mechanism(s)? Indicate the possible displacement of the mechanism(s).

:::::

::::::{admonition} Solution
:class: solution, dropdown

The following structures are mechanisms:

:::::{grid}
:class-container: center-grid

::::{grid-item-card} Structure 1
:columns: auto

```{figure} ./intro_data/mechanism_1.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

As it displaces like this:

```{figure} ./intro_data/mechanism_1_d.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

::::

::::{grid-item-card} Structure 2
:columns: auto

```{figure} ./intro_data/mechanism_2.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

As it displaces like this:

```{figure} ./intro_data/mechanism_2_d.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 4
:columns: auto

```{figure} ./intro_data/mechanism_4.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

As it displaces like this:

```{figure} ./intro_data/mechanism_4_d.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::

::::{grid-item-card} Structure 5
:columns: auto

```{figure} ./intro_data/mechanism_5.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

As it displaces like this:

```{figure} ./intro_data/mechanism_5_d.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```
::::
:::::

::::::

Given the following structures:

```{figure-start} ./intro_data/constructie3.svg
:align: center
:figclass: sticky-margin
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

- $EI = 5 \, \rm{MNm}^2$
- $EA = 200 \, \rm{kN}$
- $\Delta T_{\rm{AC}} = 34 \, ^{\circ} \rm{C}$
- $\alpha = 1 \cdot 10^{-5} \, ^{\circ} \rm{C}^{-1}$

```{figure-end}
```

:::::{exercise}
:nonumber: true

Solve the statically indeterminate force using the force method using a statically determinate structure of your own choice.

:::::

::::{admonition} Solution
:class: solution, dropdown

The structure is an open structure, so the internal degree of static indeterminacy is equal to the external degree:

```{figure} ./intro_data/stat_bepaald6.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

There are $3 + 2 + 2 = 7$ unknowns and $3 + 3 = 6$ equilibrium equations, so the structure is statically indeterminate to the first degree internally.

A possible statically determinate structure is:

```{figure} ./intro_data/stat_bepaald4.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

The temperature gradient can be modelled with a kinematic equivalent bending moment $M = EI \cdot \alpha \cdot \cfrac{\Delta T}{h} = 5000 \cdot 1 \cdot 10^{-5} \cdot \cfrac{34}{0.4} = 4.25 \, \rm{kNm}$:

```{figure} ./intro_data/stat_bepaald5.svg
:align: center
:number:
:figclass: sticky-margin
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

Now, for each of the loads the displacement can be evaluated:

-   Starting with the bending moment:

    ```{figure} ./intro_data/disp_1.svg
    :align: center
    :number:
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
    ```

    The displacement follows from the forget-me-not of a cantilever beam with a moment at the free end:

    $$ w_{\rm{C}}^{\rm{CD}} = -\cfrac{4.25 \cdot 5^2}{2 \cdot 5000} = -0.010625 \, \rm{m} $$

-   Next, the displacement due to the force of $17 \, \rm{kN}$:

    ```{figure} ./intro_data/disp_3.svg
    :align: center
    :number:
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
    ```

    The displacement follows from the forget-me-not of a cantilever beam with a force at the free end:

    $$ w_{\rm{C}}^{\rm{CD}} = \cfrac{17 \cdot 5^3}{3 \cdot 5000} = 0.141\bar{6} \, \rm{m} $$

-   Next, the statically indeterminate force $N$ on the top half of the structure:

    ```{figure} ./intro_data/disp_2.svg
    :align: center
    :number:
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
    ```

    The displacement follows from the forget-me-not of a cantilever beam with a force at the free end:

    $$ w_{\rm{C}}^{\rm{CD}} = -\cfrac{N \cdot 5^3}{3 \cdot 5000} = -0.008\bar{3} \cdot N \, \rm{m} $$

-   Finally, the statically indeterminate force $N$ on the bottom half of the structure:

    ```{figure} ./intro_data/disp_4.svg
    :align: center
    :number:
    :source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
    ```

    The displacement follows from the extension of a bar element:

    $$ w_{\rm{C}}^{\rm{BC}} = \cfrac{N \cdot 4}{200} = 0.02 \cdot N \, \rm{m} $$

Now, the deformation condition can be solved for:

$$
\begin{align*}
w_{\rm{C}}^{\rm{BC}} &= w_{\rm{C}}^{\rm{CD}}\\
0.02 \cdot N &= -0.010625 + 0.141\bar{6} - 0.008\bar{3} \cdot N\\
N &= \cfrac{37}{8} = 4.625 \, \rm{kN}
\end{align*}
$$

::::

:::::{exercise}
:nonumber: true

If this structure is to be solved with the displacement method, which degrees-of-freedom are to be considered? Provide as few degrees-of-freedom as possible.

You don't have to solve for the degrees-of-freedom.

:::::

::::{admonition} Solution
:class: solution, dropdown

```{figure} ./intro_data/dof.svg
:align: center
:number:
:source: https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/tree/main/exam_SOB_3
```

::::

```{hide-sticky-margin}
```

## Exam assignment 1 Continuum mechanics

Your own submission and its grading can be found here: [<img height="12px" src="../../figures/ANS.svg" alt="ANS" class="no-zoomies"> exam assignment Continuum mechanics 1](https://ans.app/universities/1/courses/714632/assignments/2013153/go_to).

The complete procedure and solution of the exercise is available [here](https://github.com/Structural-Mechanics-CEG/mechanics-figures-source/raw/refs/heads/main/exam_continuum/Week15_Exam_continuum_mechanics.pdf)

