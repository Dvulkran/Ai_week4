# Week 4: AI-Powered Development and Testing

This folder contains materials and implementations for Week 4 of the AI Specialization course, focusing on AI-powered code completion, automated testing, and predictive analytics.

## 📁 Folder Contents

### Python Scripts

#### `task 1.py` - AI-Powered Code Completion: Sorting Dictionaries
A comparative analysis between AI-suggested and manual implementations for sorting dictionaries.

**Features:**
- **AI-Suggested Implementation**: Uses `sorted()` with lambda functions (common pattern in modern Python)
- **Manual Implementation**: Uses `itemgetter` for better performance with explicit error handling
- **In-Place Implementation**: Memory-efficient sorting for large datasets

**Key Comparisons:**
- Performance benchmarking with 10,000+ items
- Edge case handling (missing keys, None values)
- Speed analysis between different approaches

**Usage:**
```bash
python "task 1.py"
```

#### `task 2.py` - AI-Enhanced Automated Login Testing with Selenium
Demonstrates AI-powered element detection and intelligent test execution for web automation.

**Features:**
- **Smart Element Detection**: Multiple fallback strategies for finding web elements
- **Self-Healing Selectors**: Tries multiple selectors (ID, name, XPath, CSS) until one works
- **Comprehensive Test Suite**: 
  - Valid login test
  - Invalid username test
  - Invalid password test
  - Empty fields validation test
- **Detailed Reporting**: Test execution results with timestamps and duration tracking

**Key Capabilities:**
- Intelligent element location with multiple strategies
- Robust error handling and test result logging
- Automated test report generation

**Usage:**
```bash
python "task 2.py"
```

### Jupyter Notebooks

#### `wk4_task2.ipynb` - Predictive Analytics for Resource Allocation (Task 2)
A comprehensive notebook demonstrating predictive analytics using the Breast Cancer Wisconsin dataset.

**Contents:**
- Data preprocessing and cleaning
- Feature engineering for priority classification
- Model training with Random Forest
- Performance evaluation and visualization
- Resource allocation recommendations

**Technologies Used:**
- NumPy, Pandas for data manipulation
- Scikit-learn for machine learning
- Matplotlib and Seaborn for visualization

#### `wk4_task3.ipynb` - Predictive Analytics for Resource Allocation (Task 3)
An extended implementation of predictive analytics with detailed analysis and evaluation metrics.

**Features:**
- Complete data exploration and analysis
- Priority level classification (High/Medium/Low)
- Random Forest classifier training
- Comprehensive metrics: Accuracy, F1-Score, ROC-AUC
- Cross-validation and hyperparameter tuning
- Detailed visualizations and performance reports

**Evaluation Metrics:**
- Accuracy score
- F1-Score (macro and weighted)
- Classification report
- Confusion matrix
- ROC curves and AUC scores

### Documentation Files

- **`Theory week4.pdf`** - Theoretical foundations and concepts for Week 4
- **`Part 2 Practical Implementation.pdf`** - Practical implementation guidelines
- **`Part 3 Ethical Reflection.pdf`** - Ethical considerations and reflections
- **`Bonus Task.pdf`** - Additional bonus tasks and challenges

## 🎯 Learning Objectives

This week covers:

1. **AI-Powered Code Completion**
   - Understanding AI suggestions vs manual implementations
   - Performance optimization techniques
   - Best practices for code quality

2. **Automated Testing with AI**
   - Intelligent test automation
   - Self-healing test selectors
   - Robust test suite design

3. **Predictive Analytics**
   - Machine learning model development
   - Feature engineering
   - Model evaluation and interpretation
   - Resource allocation strategies

## 🚀 Getting Started

### Prerequisites

```bash
pip install selenium pandas numpy scikit-learn matplotlib seaborn
```

### Running the Scripts

1. **Task 1 - Code Completion Comparison:**
   ```bash
   python "task 1.py"
   ```

2. **Task 2 - Login Testing:**
   ```bash
   python "task 2.py"
   ```
   *Note: Requires Chrome browser and ChromeDriver installed*

3. **Notebooks:**
   - Open `wk4_task2.ipynb` or `wk4_task3.ipynb` in Jupyter Notebook/Lab
   - Run cells sequentially to execute the analysis

## 📊 Key Concepts Demonstrated

- **AI-Assisted Development**: Comparing AI suggestions with manual implementations
- **Test Automation**: Building resilient automated test suites
- **Machine Learning**: End-to-end ML pipeline from data preprocessing to model evaluation
- **Data Science Workflow**: Exploratory data analysis, feature engineering, and model training

## 🔍 Technical Highlights

- **Performance Optimization**: Comparing lambda vs itemgetter for sorting operations
- **Robust Testing**: Multi-strategy element detection for web automation
- **ML Best Practices**: Proper train/test splits, cross-validation, and hyperparameter tuning
- **Data Visualization**: Comprehensive plots for model interpretation

## 📝 Notes

- All scripts include detailed comments and documentation
- Notebooks follow a structured approach with clear sections
- Performance benchmarks are included for optimization comparisons
- Test suites include edge case handling and error management

---

*Week 4 - AI Specialization Course*

