# 2-Link Robot Arm: Inverse Kinematics + Statics Simulator

Click anywhere and a two-link planar arm moves its tip there using analytic inverse kinematics. The joints move at a limited speed, like real motors, and a live readout shows the torque each motor needs to hold the arm in its current pose.

![Demo](./demo.gif)

## Run

```bash
pip install pygame
python 2_Link_Arm.py
```

## Controls

- **Left click:** set the target for the arm's tip
- **Boxes (top left):** click one, type a value, press Enter to apply, Esc to cancel
  - `L1`, `L2`: link lengths (m)
  - `M1`, `M2`: link masses (kg)
  - `Mp`: payload mass at the tip (kg)

## Features

- Analytic IK with both elbow solutions; the elbow-up solution is chosen based on which side of the base the target is
- Unreachable targets handled: the arm stretches toward targets that are too far and folds back for targets that are too close
- Joint speed limit in rad/s, independent of frame rate
- Live holding torque for each joint, derived two independent ways (free-body diagrams and potential energy) and checked against hand-calculated values

## Assumptions

- Links are uniform rods; the payload is a point mass at the tip
- Torques are **static holding torques**: the arm's inertia and friction are not modelled yet
- SI units throughout (rendering scale: 500 px per metre)

## Symbols

| Symbol | Meaning |
|---|---|
| $L_1, L_2$ | link lengths |
| $m_1, m_2, m_p$ | masses of link 1, link 2 and the payload |
| $\theta_1, \theta_2$ | shoulder angle (from horizontal), elbow angle (relative to link 1) |
| $\varphi_1 = \theta_1,\ \varphi_2 = \theta_1 + \theta_2$ | absolute angles of each link |
| $(x, y)$ | target position relative to the base |
| $d = \sqrt{x^2 + y^2}$ | distance from base to target |

---

![2 Link Arm](./2_link_diagram.png)

## Kinematics

**Forward kinematics**

$$p_{\text{elbow}} = (L_1\cos\theta_1,\ L_1\sin\theta_1)$$

$$p_{\text{tip}} = (L_1\cos\theta_1 + L_2\cos\varphi_2,\ L_1\sin\theta_1 + L_2\sin\varphi_2)$$

**Inverse kinematics** (law of cosines on the base–elbow–tip triangle)

$$D = \cos\theta_2 = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2L_1L_2}$$

$$\theta_2 = \operatorname{atan2}\left(\pm\sqrt{1 - D^2},\ D\right)$$

$$\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}(L_2\sin\theta_2,\ L_1 + L_2\cos\theta_2)$$

The $\pm$ gives the two elbow solutions.

**Reachability**

$$|L_1 - L_2| < d < L_1 + L_2$$

---

![2 Link Arm Free Body Diagram](./2_link_diagram_physics.png)

## Statics

**Centres of mass**

$$l_{c1} = \frac{L_1}{2}, \qquad l_{c2} = \frac{L_2}{2}, \qquad l_{c2}' = \frac{m_2\,l_{c2} + m_p\,L_2}{m_2 + m_p}$$

$l_{c2}'$ is the combined centre of mass of link 2 and the payload, measured from the elbow.

**Potential energy**

$$V = g\left[m_1\,l_{c1}\sin\varphi_1 + (m_2 + m_p)\left(L_1\sin\varphi_1 + l_{c2}'\sin\varphi_2\right)\right]$$

**Holding torques** (virtual work: $\tau_i = \partial V / \partial \theta_i$)

$$\tau_1 = g\left[m_1\,l_{c1}\cos\varphi_1 + (m_2 + m_p)\left(L_1\cos\varphi_1 + l_{c2}'\cos\varphi_2\right)\right]$$

$$\tau_2 = g\,(m_2 + m_p)\,l_{c2}'\cos\varphi_2$$

Both results match an independent derivation using free-body diagrams.

**Worst case: arm fully horizontal** ($\varphi_1 = \varphi_2 = 0$)

$$\tau_1^{\max} = g\left[m_1\,l_{c1} + (m_2 + m_p)(L_1 + l_{c2}')\right]$$

$$\tau_2^{\max} = g\,(m_2 + m_p)\,l_{c2}'$$

With the default parameters ($L_1 = 0.36$ m, $L_2 = 0.30$ m, $m_1 = 0.5$ kg, $m_2 = 0.4$ kg, $m_p = 0.2$ kg): **$\tau_1^{\max} = 4.18$ N·m, $\tau_2^{\max} = 1.18$ N·m**. The arm pointing the other way ($\varphi = \pi$) gives the same magnitudes with the opposite sign.

## Roadmap

- [ ] Joint limits
- [ ] Motor torque limits (reject poses that overload a motor)
- [ ] Dynamics (inertia) with PD control and gravity compensation