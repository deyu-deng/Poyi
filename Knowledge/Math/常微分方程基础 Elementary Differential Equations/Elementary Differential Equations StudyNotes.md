---
id: note-20260503-izlg
title: Elementary Differential Equations StudyNotes
type: note
tags:
  - mathematics
  - differential-equations
  - calculus
concepts:
  - 常微分方程
  - 一阶微分方程
  - 通解
  - 特解
  - 斜率场
  - 可分离变量方程
  - 一阶线性方程
  - 积分因子
  - 牛顿冷却定律
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: ''
---

### Chapter 1: First-Order Differential Equations


  #### 1.1 Differential Equations and Mathematic...'
---

### Chapter 1: First-Order Differential Equations

#### 1.1 Differential Equations and Mathematical Models
**Core Concept**:  
Differential equations model rate-of-change relationships (physics, biology, economics).

**Example 1.1: Newton's Cooling Law**  
> Temperature $T(t)$ cools proportionally to difference from ambient $T_0$:  
> $$\frac{dT}{dt} = -k(T - T_0)$$  
> **Problem-Solving Tips**:  
> 1. Identify key variables ($T$, $T_0$, $k$)  
> 2. Translate physical law → DE  
> 3. Initial condition: $T(0) = T_1$

![Newton Cooling](https://via.placeholder.com/400x200?text=Temperature curve: T(t) decays exponentially to T₀)
*Fig 1.1: Temperature vs. time ($T(t) = T_0 + (T_1 - T_0)e^{-kt}$)*

---

#### 1.2 General and Particular Solutions
**Key Difference**:

| Type            | Meaning                                    | Example                |
| --------------- | ------------------------------------------ | ---------------------- |
| General Soln    | Contains arbitrary constants (count=order) | $y = Ce^x$ (1st-order) |
| Particular Soln | Specific solution with initial condition   | $y = 2e^x$ ($C=2$)     |

**Example 1.2**: General & particular soln of $\frac{dy}{dx} = 2x$  
> **Solution**:  
> $$\int dy = \int 2x \, dx \implies y = x^2 + C \quad \text{(general)}$$  
> $y(0)=1 \implies 1 = 0 + C \implies C=1$  
> **Particular**: $y = x^2 + 1$  
> **Tips**:  
> 1. Number of constants = order of DE  
> 2. Apply ICs to get particular solution

---

#### 1.3 Slope Fields and Solution Curves
**Slope field**: Arrows at each point $(x,y)$ showing $\frac{dy}{dx}$.

**Example 1.3**: Slope field for $\frac{dy}{dx} = x + y$  
> - At $(0,0)$: slope = $0+0=0$  
> - At $(1,1)$: slope = $1+1=2$  
> - At $(-1,0)$: slope = $-1+0=-1$  

![Slope Field](https://via.placeholder.com/400x200?text=Slope field: arrows show direction)
*Fig 1.3: Slope field for $\frac{dy}{dx}=x+y$*

**Tips**:  
- Use software (Python `matplotlib`) to visualize  
- Solution curves must match slope field at every point

---

#### 1.4 Separable Equations
**Standard Form**: $\frac{dy}{dx} = f(x)g(y)$  
**Solution**: $\frac{dy}{g(y)} = f(x)dx$ → Integrate both sides

**Example 1.4**: Solve $\frac{dy}{dx} = y^2 \cos x$  
> **Solution**:  
> $$\int \frac{dy}{y^2} = \int \cos x \, dx \implies -\frac{1}{y} = \sin x + C$$  
> $$\therefore y = -\frac{1}{\sin x + C}$$  
> **Tips**:  
> 1. Check $g(y)=0$ (e.g., $y=0$) as potential solution  
> 2. Avoid division by zero (handle $y=0$ separately)

---

#### 1.5 First-Order Linear Equations
**Standard Form**: $\frac{dy}{dx} + P(x)y = Q(x)$  
**General Solution**:  
$$y = e^{-\int P(x)dx} \left( \int Q(x)e^{\int P(x)dx} dx + C \right)$$

**Example 1.5**: Solve $\frac{dy}{dx} + 2xy = x$  
> **Solution**:  
> $P(x) = 2x$, $\mu = e^{\int 2x dx} = e^{x^2}$  
> Multiply by $\mu$: $\frac{d}{dx}(y e^{x^2}) = x e^{x^2}$  
> $$y e^{x^2} = \frac{1}{2} e^{x^2} + C \implies y = \frac{1}{2} + C e^{-x^2}$$  
> **Tips**:  
> 1. **Key step**: Compute $\mu(x) = e^{\int P dx}$  
> 2. Write as $\frac{d}{dx}(\mu y) = \mu Q$  
> 3. **Common mistake**: $\mu = e^{\int Q dx}$ (wrong!)

---

#### 1.6 Exact Equations
**Condition**: $M dx + N dy = 0$ exact ⇨ $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$

**Example 1.6**: Check if $(3x^2 + y)dx + (x + 2y)dy = 0$ is exact  
> **Solution**:  
> $M = 3x^2 + y$, $N = x + 2y$  
> $\frac{\partial M}{\partial y} = 1$, $\frac{\partial N}{\partial x} = 1$ → **Exact**  
> **Solution**:  
> $u = \int M dx = x^3 + xy + h(y)$  
> $\frac{\partial u}{\partial y} = x + h'(y) = N \implies h(y) = y^2$  
> **General Solution**: $x^3 + xy + y^2 = C$  
> **Tips**:  
> 1. Integrate $M$ first (if simpler)  
> 2. If not exact, find integrating factor $\mu$

---

### Chapter 2: Higher-Order Linear Equations

#### 2.3 Constant Coefficient Homogeneous Equations
**Characteristic Equation Method**:  
$$y'' + py' + qy = 0 \xrightarrow{\text{char. eq.}} r^2 + pr + q = 0$$

**General Solutions**:
| Roots                     | General Solution                     |
|---------------------------|--------------------------------------|
| Two distinct reals $r_1, r_2$ | $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$ |
| Repeated root $r$         | $y = (C_1 + C_2 x) e^{r x}$        |
| Complex $r = \alpha \pm \beta i$ | $y = e^{\alpha x}(C_1 \cos \beta x + C_2 \sin \beta x)$ |

**Example 2.3**: Solve $y'' - 2y' + 5y = 0$  
> **Solution**: $r^2 - 2r + 5 = 0 \implies r = 1 \pm 2i$  
> **General Soln**: $y = e^x (C_1 \cos 2x + C_2 \sin 2x)$  
> **Tips**:  
> 1. Real part $\alpha = -\frac{p}{2}$, imaginary part $\beta = \frac{\sqrt{4q - p^2}}{2}$  
> 2. Use Euler's formula for simplification

---

#### 2.5 Nonhomogeneous Equations & Undetermined Coefficients
**General Solution**: $y = y_h + y_p$  
**Form of $y_p$**:
| Nonhomogeneous Term $f(x)$ | $y_p$ Form                          | Adjust? |
|----------------------------|-------------------------------------|---------|
| Polynomial $P_m(x)$        | $Q_m(x)$ (same degree)              | No      |
| $e^{\lambda x}$            | $A e^{\lambda x}$                  | If $\lambda$ is root |
| $e^{\lambda x} \cos \beta x$ | $e^{\lambda x}(A \cos \beta x + B \sin \beta x)$ | If $\lambda \pm i\beta$ is root |

**Example 2.5**: Solve $y'' - 3y' + 2y = x e^x$  
> **Solution**:  
> - Homogeneous: $y_h = C_1 e^x + C_2 e^{2x}$  
> - $f(x) = x e^x$, $\lambda=1$ is root → $y_p = x(Ax + B)e^x$  
> - Substitute to find $A = -\frac{1}{2}, B = -1$  
> **General Soln**: $y = C_1 e^x + C_2 e^{2x} - \frac{1}{2}x^2 e^x - x e^x$  
> **Tips**:  
> 1. **First check if $\lambda$ is a characteristic root**  
> 2. If yes, multiply $y_p$ by $x^k$ ($k$=multiplicity)  
> 3. Simplify $y_p$ before substitution

---

#### 2.7 RLC Circuit Model
**Equation**: $L \frac{d^2 q}{dt^2} + R \frac{dq}{dt} + \frac{1}{C} q = E(t)$  
**Example 2.7**: $L=1, R=2, C=0.5, E(t)=\sin t$ → Solve for $q(t)$  
> **Solution**:  
> Equation: $\frac{d^2 q}{dt^2} + 2 \frac{dq}{dt} + 2q = \sin t$  
> - Homogeneous: $q_h = e^{-t}(C_1 \cos t + C_2 \sin t)$  
> - Particular: $q_p = A \cos t + B \sin t$  
> - Solve: $A = -\frac{2}{5}, B = \frac{1}{5}$  
> **General Soln**: $q(t) = e^{-t}(C_1 \cos t + C_2 \sin t) - \frac{2}{5} \cos t + \frac{1}{5} \sin t$  
> **Tips**:  
> 1. $q$ = charge, $i = \frac{dq}{dt}$ = current  
> 2. Damping: $R^2 < \frac{4L}{C}$ (underdamped, as $4 < 8$)

![RLC Circuit](https://via.placeholder.com/400x150?text=RLC Circuit: L in series with R and C, voltage source E(t))
*Fig 2.7: RLC series circuit*

---

### Chapter 3: Power Series Methods

#### 3.2 Series Solutions at Ordinary Points
**Example 3.2**: Solve $y'' + xy = 0$ at $x=0$  
> **Solution**: Assume $y = \sum_{n=0}^{\infty} a_n x^n$  
> $y'' = \sum_{n=2}^{\infty} n(n-1)a_n x^{n-2} = \sum_{n=0}^{\infty} (n+2)(n+1)a_{n+2} x^n$  
> Substitute:  
> $$\sum_{n=0}^{\infty} (n+2)(n+1)a_{n+2} x^n + \sum_{n=0}^{\infty} a_n x^{n+1} = 0$$  
> Recurrence: $(n+2)(n+1)a_{n+2} + a_{n-1} = 0$ ($n \geq 1$)  
> With $a_0 = A, a_1 = B$:  
> $a_2 = 0, a_3 = -\frac{A}{6}, a_4 = -\frac{B}{12}, a_5 = 0, a_6 = \frac{A}{180}, \dots$  
> **Solution**:  
> $$y = A \left(1 - \frac{x^3}{6} + \frac{x^6}{180} - \cdots \right) + B \left(x - \frac{x^4}{12} + \frac{x^7}{504} - \cdots \right)$$  
> **Tips**:  
> 1. Start recurrence from $n=0$ (handle $n=0$ separately)  
> 2. Coefficients alternate due to $x$ in equation

---

### Chapter 4: Laplace Transform Methods

#### 4.2 Transforming Initial Value Problems
**Example 4.2**: Solve $y' + 2y = e^{-t}$, $y(0)=1$  
> **Solution**:  
> $\mathcal{L}\{y'\} + 2\mathcal{L}\{y\} = \mathcal{L}\{e^{-t}\}$  
> $sY(s) - 1 + 2Y(s) = \frac{1}{s+1} \implies Y(s) = \frac{1}{s+1}$  
> **Inverse**: $y(t) = e^{-t}$  
> **Tips**:  
> 1. Initial condition directly used in $\mathcal{L}\{y'\} = sY(s) - y(0)$  
> 2. Use standard transform table (avoid integration)

---

#### 4.5 Laplace Transform for Periodic Functions
**Formula**: $\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-sT}} \int_0^T e^{-st} f(t) dt$  
**Example 4.5**: Rectangular pulse $f(t)=1$ ($0 \leq t < T$), period $2T$  
> **Solution**:  
> $$\mathcal{L}\{f(t)\} = \frac{1}{1 - e^{-2sT}} \int_0^T e^{-st} dt = \frac{1 - e^{-sT}}{s(1 - e^{-2sT})} = \frac{1}{s(1 + e^{-sT})}$$  
> **Tips**:  
> 1. Use periodicity: $\int_0^{2T} = \int_0^T + \int_T^{2T}$  
> 2. Factor denominator: $1 - e^{-2sT} = (1 - e^{-sT})(1 + e^{-sT})$

---

## 学习建议
1. **核心重点**：一阶方程（分离变量、线性）、二阶常系数（特征方程）、Laplace变换（初值问题）
2. **高频考点**：  
   - 待定系数法（特解形式选择）  
   - 恰解的条件与求解  
   - RLC电路建模
3. **避坑指南**：  
   - 积分因子 $\mu = e^{\int P dx}$（非 $Q$）  
   - 复根解中 $\alpha, \beta$ 的计算  
   - 代入特解前先化简表达式
4. **推荐练习**：  
   - 《常微分方程基础》爱德华兹 第3版（Ch1-4）  
   - 重点做：1.4, 1.5, 2.3, 2.5, 4.2 例题及习题

> 本笔记严格按爱德华兹教材目录编排，覆盖核心概念、解题技巧与典型例题，附图示辅助理解。建议配合教材例题练习，重点掌握解题步骤而非死记公式。
