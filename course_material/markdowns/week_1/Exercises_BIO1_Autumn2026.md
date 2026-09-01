# **BIO1 – The physical principles of life** 

27020 Bioengineering · Exercises · Autumn 2026 

#### **How to work with these exercises** 

- These are order-of-magnitude estimates. One or two significant figures is all that is expected. 

- Every part marked with an arrow has a matching question in the DTU Learn quiz. Work out the number here, then enter it there. 

- Parts without an arrow are discussion questions. There is no single number to find — discuss them in your group. 

- All the formulas you need are either given below or on the lecture slides. 

#### **Constants** 

- Avogadro's number NA = 6.02 · 10²³ mol⁻¹ ; gas constant R = NA·kB = 8.314 J mol⁻¹ K⁻¹ 

- Elementary charge e = 1.60 · 10⁻¹⁹ C ; vacuum permittivity ε₀ = 8.85 · 10⁻¹² F/m 

- Boltzmann constant kB = 1.38 · 10⁻²³ J/K ; kBT ≈ 4.1 · 10⁻²¹ J at room temperature 

- Water: viscosity η = 1.0 · 10⁻³ Pa s ; surface tension γ = 0.073 N/m ; density ρ = 1000 kg/m³ ; 

- g = 9.81 m/s² 

## **Question 1 – The energy budget of a cell** 

### **1a) How much ATP do you make in a day?** 

Your body runs on ATP. Here you estimate how much of it you have to make every day. 

#### **Given:** 

- You take up 2000 kcal of energy per day (1 kcal = 4.184 kJ). 

- About half of that energy is used to make ATP. 

- Making one mole of ATP from ADP and phosphate costs about 30 kJ. 

- The molar mass of ATP is 507 g/mol. 

Task: Calculate the mass of ATP your body produces per day. Compare it with your own body weight. Your body only contains about 50 g of ATP at any moment — how can it then produce that much per day? 

_→ Quiz question BIO1-01_ 

### **1b) The cell membrane as a capacitor** 

A cell holds a small excess of negative charge on the inside of its membrane, and a matching positive charge on the outside. This gives a voltage across the membrane of about −70 mV. 

We model this as a plate capacitor (Figure 1): the two "plates" are the inner and outer surfaces of the membrane, and the lipid bilayer between them is the insulator. 



<!-- Start of picture text -->
wewus<br>[7 Distance a<br>+Q -Q<br>Lead Lead<br>Conductive plate<br>with area = A<br>Dielectric with<br>permitivty «|<br><!-- End of picture text -->

_Figure 1: Plate capacitor. Charges of equal size but opposite sign sit on two plates of area A, separated by an insulator of thickness d and permittivity ε₀εr._ 

#### **Given:** 

- The cell is a sphere of 10 µm diameter. 

- All the salt inside it is KCl at a concentration of 150 mM. 

- Membrane thickness d = 5 nm, relative permittivity εr = 5. 

- Membrane voltage V = −70 mV. 

Formulas (see the slide "Energy stored in charge separation"): capacitance C = ε₀ εr A / d, charge Q = C V, stored energy E = Q V / 2. 

#### **Work through the following steps:** 

i. How many potassium ions are inside the cell? 

- _→ Quiz question BIO1-02_ 

ii. How many excess negative charges have to sit on the inner surface of the membrane to give a voltage of −70 mV? (First find the area A, then C, then Q, then divide by the elementary charge.) 

- _→ Quiz question BIO1-03_ 

iii. Roughly one negative ion in how many is this excess charge? (Compare your answers to i and ii.) 

- _→ Quiz question BIO1-04_ 

iv. How many ATP molecules could be made from the energy stored in this charge separation? 

_→ Quiz question BIO1-05_ 

v. Discuss: what is the advantage of storing energy as a membrane potential rather than as ATP? 

## **Question 2 – How far does diffusion get you?** 

Neurotransmitters are small molecules used to send signals, for example from a nerve cell to a muscle cell. Their diffusion coefficient is about D = 10⁻⁹ m²/s. 

Useful: the time needed to diffuse a distance x is roughly t ≈ x² / (2D). 

### **2a) Two distances** 

How long does a dopamine molecule need to diffuse across: 

- the gap between two brain cells (the synaptic cleft, about 20 nm)? 

- a whole nerve cell (about 100 µm across)? 

_→ Quiz question BIO1-06 and BIO1-07_ 

### **2b) A bigger molecule** 

A typical protein has a diameter about 10 times larger than a dopamine molecule. Use the Stokes–Einstein relation D = kBT / (6πηR) to find its diffusion coefficient, and then the time it needs for the same two distances. 

_→ Quiz question BIO1-08_ 

### **2c) From brain to leg** 

You decide to kick a football, and your brain releases a spike of neurotransmitters. If those molecules had to diffuse all the way from your brain to your leg (about 1 m), how long would it take? Is this how your brain actually talks to your leg? If not, how does it do it? 

_→ Quiz question BIO1-09_ 

### **2d) Should a bacterium swim or wait?** 

A bacterium sits in a region with little food. There is more food some distance away. It has two options: swim there, or stay put and wait for the food molecules to diffuse to it. Swimming only pays off if the bacterium arrives before diffusion has evened out the difference anyway. 

#### **Given:** 

- Swimming speed v = 30 µm/s, so the distance swum after time t is x = v t. 

- Food diffuses with D = 500 µm²/s, so the typical distance a food molecule spreads in time t is x = √(2 D t). 

Task: Using Python, plot both distances against time in the same figure. Read off where the two curves cross, and calculate that crossing point. Above which distance does swimming pay off? 

- _→ Quiz question BIO1-10_ 



<!-- Start of picture text -->
distance (um)<br>a<br>4<br>80 4<br>7<br>60 constant velocity ~ZA<br>4<br>4 A diffusion<br>a<br>20 ZO<br>4 “<br>JZ<br>4<br>time (s)<br>0.5 1.0 1.5 2.0 2.5 3.0<br><!-- End of picture text -->

**Bonus (harder): How many glucose molecules must be waiting at the destination for the trip to be worth the effort?** 

Assume the bacterium is a sphere of radius R = 1 µm and that all the energy it spends goes into overcoming drag. The drag force is F = 6πηRv and the power needed is P = F v. One glucose molecule yields 38 ATP, and one ATP is worth about 20 kBT. 

## **Question 3 – Life in saturated brine** 

Some organisms live in saturated salt solutions. Water inside their cells has a strong tendency to flow out, into the surrounding brine. 



_Figure 2: Algal blooms turn a salt lake in China red and purple._ 

### **3a) How strong is the pull?** 

Calculate the osmotic pressure of a saturated NaCl solution at 25 °C, assuming it behaves as an ideal solution. 

#### **Given:** 

- The solution is 26.3 % NaCl by weight and has a density of 1.202 kg/L. 

- The molar mass of NaCl is 58.44 g/mol. 

- Osmotic pressure: Π = c R T, where c is the concentration of dissolved particles. 

- Careful: each NaCl unit gives two ions in solution. 

- _→ Quiz question BIO1-11_ 

### **3b) How do they survive it?** 

Discuss how microorganisms living under such conditions (for example in the Dead Sea) can cope. 

## **Question 4 – How tall can a tree be?** 

The coastal redwoods of Northern California grow to well over 100 m. What limits their height is the need to get water all the way to the top. Capillary action is one of the processes involved. 

### **4a) How thin would the capillaries have to be?** 

Jurin's law gives the height h that a liquid rises in a capillary of radius r₀: 

**h = 2 γ cos Θ / (ρ g r₀)** 

**Given:** 

- Assume a very hydrophilic surface, i.e. a contact angle Θ ≈ 0, so cos Θ = 1. 

- Water: γ = 0.073 N/m, ρ = 1000 kg/m³, g = 9.81 m/s². 

Task: Calculate the capillary radius that would be needed to raise water by 100 m. The water channels in a tree (the xylem) are a few micrometres wide — what does your result tell you? 

_→ Quiz question BIO1-12_ 

### **4b) What else is going on?** 

Discuss which other physical processes help move water up a very tall tree. 

## **Question 5 – Blood flow in a capillary** 

Here you estimate how fast blood moves through one of the thinnest blood vessels in your body. 

**Given:** 

- Capillary diameter d = 5 µm. 

- The pressure drops by about 3000 Pa per cm along the capillary. 

- Use the viscosity of water, η = 10⁻³ Pa s. 

- Average flow velocity: v = Δp d² / (32 η l). You get this by dividing the average flow rate from the lecture slide by the cross-sectional area A = π (d/2)². 

Task: Calculate the average flow speed in m/s. The measured value is 0.5 mm/s — comment on the difference. 

- _→ Quiz question BIO1-13_ 

