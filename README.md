# OpenQS

### Open-Source Quantity Surveying Toolkit

OpenQS is a Python-based open-source project for quantity
surveyors, construction estimators, contractors and students.

The project aims to automate repetitive construction measurement
and estimating tasks while improving calculation transparency.

## Current Features

- Rectangular concrete slab volume calculation
- Full-depth opening deductions
- Configurable wastage allowances
- Input validation and error handling
- Decimal-based calculations

## Installation

Download the repository and extract its contents.

### Requirements

- Python 3.6 or newer
- No external Python packages required

## Usage

Open a terminal in the project directory and run:

```bash
python concrete.py
```

## Example Calculation

| Parameter | Value |
|-----------|-------|
| Length | 10 m |
| Width | 5 m |
| Thickness | 150 mm |
| Openings | 2 m² |
| Wastage | 5% |
| Net concrete volume | 7.20 m³ |
| Additional allowance | 0.36 m³ |
| Total concrete required | 7.56 m³ |

### Calculation Method

Net volume = (Length × Width − Openings) × Thickness

Thickness is converted from millimetres to metres.

Total volume = Net volume × (1 + Allowance / 100)

## Development Roadmap

- [x] Concrete slab quantity calculator
- [ ] Blockwork quantity calculator
- [ ] Plastering and rendering estimator
- [ ] Painting quantity estimator
- [ ] Reinforcement quantity calculator
- [ ] Material and labour rate analysis
- [ ] Automated Bill of Quantities generation
- [ ] Excel export integration
- [ ] Construction cost monitoring

## Project Status

Early development. Only the concrete slab calculator is
currently implemented.

## Contributing

Contributions from quantity surveyors, construction professionals
and software developers are welcome.

Feel free to report issues, suggest improvements or submit
pull requests.

## Maintainer

**Ahmad Umar**

Quantity Surveying Student and Construction Estimator

Nigeria

GitHub: [Ahmad-U26](https://github.com/Ahmad-U26)

## Disclaimer

OpenQS is an estimation tool. Users should independently verify
calculations against project drawings, specifications and
applicable measurement standards.

## License

This project is licensed under the MIT License.
