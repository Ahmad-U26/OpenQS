# OpenQS 0.2 preview

Download [OpenQS.html](https://github.com/Ahmad-U26/OpenQS/raw/refs/heads/main/OpenQS.html) and open the saved file in Chrome or Edge. No installation, login or network connection is needed for calculations. The browser tool uses JavaScript. The original Python command-line calculator remains available separately for concrete.

Choose an element. Replace the example dimensions and enter local rates. Enter numbers without commas or units. Export the active estimate before closing the page. The Excel file is a snapshot of inputs and results. Change values in the calculator and export again to recalculate.

## Check the examples

Use **Reset example** on each tab. All examples include a 5% ordering allowance. This is a sample input, not a recommended waste factor.

| Element | Independent check | Order |
|---|---|---:|
| Concrete | (10 × 5 − 2) m² × 0.15 m = 7.2 m³ net | 7.56 m³ |
| Blockwork | 27 m² ÷ (0.45 × 0.225 m²) × 1.05 | 280 blocks |
| Painting | 27 m² × 2 coats ÷ 10 m²/L × 1.05 = 5.67 L | 2 tins of 4 L |

For a cost check, use the painting example with ₦100 per tin, ₦30 other materials, 0.5 labour hours per m² per coat and ₦10 per hour. These are artificial test prices. Two tins cost ₦200 and 27 labour hours cost ₦270. Expect ₦500 total including other materials, or ₦18.52 per net m².

## Measurement limits

Measure one rectangle at a time. Deduct only relevant non-overlapping openings. Verify deductions against the project's measurement rules. Use nominal block sizes including joints. Account for mortar and sundries separately. Paint assumes one face, one product and one tin size. Recalculate separately for primer. Ordering quantities are not BOQ quantities. Check drawings, coverage and rates before procurement. Costs exclude overhead, profit and tax.

## Help test OpenQS

Try one example, then use your own non-confidential measurements. Compare against your manual calculation. [Open an issue](https://github.com/Ahmad-U26/OpenQS/issues/new) with the element, inputs and units, expected result, actual result and browser. Include a short explanation of any unclear step. Keep client documents and identifying details private.

Developers can run the 16 checks from the project folder with Node.js 22 or later using `node --test test_openqs.cjs`. Node.js is optional for users.
