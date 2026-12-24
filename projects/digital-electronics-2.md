# Digital Electronics 2 · FPGA vending machine

> [Current case study and verification](https://github.com/DoubelKiller/fpga-digital-design/blob/main/vending-machine/CASE-STUDY.md). This page preserves earlier links.

**[Eduard Lych](https://github.com/DoubelKiller) · Technical University of Denmark · DTU 02139 · Group 12 · May 2024**

Our four-person team built a soft-drink vending machine on a Basys 3 FPGA. The board used pushbuttons for 2 and 5 kr coins, five switches for price, four seven-segment digits for money and 14 LEDs for stock. Two more LEDs signalled a sale or a rejected purchase.

[Project and build instructions](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/FPGA%20Vending%20Machine) · [Chisel modules](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/FPGA%20Vending%20Machine/archive/design) · [Offline demo](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/Vending-Machine.html) · [Verification](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/FPGA%20Vending%20Machine/verification)

## The last can

A customer has 10 kr, the price is 4 kr and one can remains. There is enough money for two drinks. The controller must sell just one, even if the customer holds the button down. It must also remember the 6 kr left over when someone refills the machine.

![Events from Verilog simulation with credit, inventory LEDs and output signals](https://raw.githubusercontent.com/DoubelKiller/DoubelKiller/main/projects/FPGA%20Vending%20Machine/assets/last-can.svg)

*Selected events from the [full-machine simulation](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/verification/machine_tb.sv). The customer releases Buy between attempts. The same sequence is available in the offline demo under Last can.*

The test reaches that situation through the real inputs. Twelve 5 kr coins and one 2 kr coin bring the balance to 62 kr. Thirteen purchases at 4 kr leave 10 kr and one can. Holding Buy through the next five clocks keeps the release LED lit without a second debit. A new press raises the alarm. Refill restores 14 cans, and another purchase leaves 2 kr and 13 cans.

## Where the state lives

The team initially considered putting the arithmetic and purchase comparison in the datapath. That would have routed most button events through both blocks. In the submitted design, the [controller](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/archive/design/FSM.scala) computes the next balance and updates inventory. The [top level](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/archive/design/VendingMachine.scala) stores the balance and feeds it back on the next clock.

```mermaid
flowchart TD
    B["Coin, Buy and Refill buttons"] --> F["Six-state controller"]
    P["Five price switches"] --> F
    F -->|"Next credit"| R["Seven-bit credit register"]
    R -->|"Current credit"| F
    F --> L["Inventory, release and alarm LEDs"]
    P --> D["Decimal scan or idle text"]
    R --> D
    D --> S["Four seven-segment digits"]
```

One 14-bit register does two jobs. Its bits directly drive the stock LEDs, and a zero value means empty. A sale shifts the mask left and drops one lit bit. Refill writes 14 ones. The credit register does not change during refill.

A held coin button produces one event because the circuit compares the current sample with the previous one. Mechanical bounce can still create multiple rising edges. A hardware revision could add input synchronisation and require the level to stay stable for a defined interval.

## A display error that lasts one clock

The [numeric display](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/archive/design/BCD.scala) uses one decoder for four digits. Each slot selects the price or credit, then the tens or ones digit. The packed decimal value passes through a register. The digit position changes immediately.

With **05 kr in credit and a price of 04 kr**, the first clock of the credit-ones slot still shows 4. One clock later it shows 5. Sampling only after the display settles misses this mismatch.

| At the change from price to credit | Selected position | Digit on the pins |
| --- | --- | --- |
| Original, first clock | Credit ones | 4 |
| Original, second clock | Credit ones | 5 |
| Revised, first clock with credit selected | Credit ones | 5 |

The [standalone revision](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/revision/AlignedDisplay.scala) registers the position alongside the packed number. Both signals arrive one clock later and refer to the same slot. The [display tests](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/verification/DisplaySpec.scala) checked all 3,200 price and credit pairs at three clocks per position. All **38,400** position and segment samples matched. The archived top level keeps the original module for comparison.

## What the simulation established

| Test | Result |
| --- | --- |
| [Buy decisions from idle](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/verification/controller_tb.sv) | 100 balances × 32 prices × 15 stock levels. All 48,000 matched, with 37,842 releases and 10,158 alarms. |
| Coin updates | Both denominations for every credit value from 0 to 99. All 200 matched the 99 kr cap. |
| Original display | All 3,200 settled frames matched. A directed test reproduced the one-clock handover at both boundaries. |
| Idle text | All ten four-character windows matched, including the return to the first window. |

One policy choice matters at zero price. The circuit still requires positive credit. With zero credit it raises the alarm. With 2 kr it sells the can and leaves the full 2 kr. The tests preserve this behaviour so a future specification change would be explicit.

## Team and evidence

I was a member of DTU Group 12. The May 2024 report credits Signe L. and Laurits H. with most of the design, coding, testing and debugging. They wrote the report with Rissi T. The team tested the machine on a Basys 3 board.

The [source archive](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/FPGA%20Vending%20Machine/archive) reconstructs the six Chisel design listings and the original waveform test from the report. The portfolio adds a reproducible build, [generated Verilog](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/FPGA%20Vending%20Machine/generated/VendingMachine.v), self-checking tests, a separate display revision and an offline transaction model. The new results come from ChiselTest and Icarus Verilog simulation. No fresh board measurements were taken.
