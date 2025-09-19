#!/bin/bash

# Sauce Labs Demo App Test Automation
# Script to run tests on different platforms

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    print_status "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
print_status "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
print_status "Installing dependencies..."
pip install -r requirements.txt

# Create directories
mkdir -p screenshots
mkdir -p reports
mkdir -p allure-results

# Check environment variables
if [ -z "$BROWSERSTACK_USERNAME" ] || [ -z "$BROWSERSTACK_ACCESS_KEY" ]; then
    print_warning "BrowserStack credentials not found in environment variables."
    print_warning "Please set BROWSERSTACK_USERNAME and BROWSERSTACK_ACCESS_KEY"
    print_warning "export BROWSERSTACK_USERNAME=your_username"
    print_warning "export BROWSERSTACK_ACCESS_KEY=your_access_key"
fi

# Default platform
PLATFORM=${1:-android}

# Function to run tests
run_tests() {
    local platform=$1
    print_status "Running tests on $platform..."

    pytest tests/ \
        --platform=$platform \
        --alluredir=allure-results \
        --html=reports/report_${platform}.html \
        --self-contained-html \
        -v
}

# Function to generate Allure report
generate_allure_report() {
    if command -v allure &> /dev/null; then
        print_status "Generating Allure report..."
        allure generate allure-results --clean -o allure-report
        print_status "Allure report generated in allure-report/ directory"
        print_status "To view report: allure open allure-report"
    else
        print_warning "Allure command not found. Install Allure to generate detailed reports."
        print_warning "Visit: https://docs.qameta.io/allure/#_installing_a_commandline"
    fi
}

# Main execution
case $PLATFORM in
    android)
        run_tests "android"
        ;;
    ios)
        run_tests "ios"
        ;;
    both)
        run_tests "android"
        run_tests "ios"
        ;;
    *)
        print_error "Invalid platform: $PLATFORM"
        print_status "Usage: $0 [android|ios|both]"
        exit 1
        ;;
esac

# Generate reports
generate_allure_report

print_status "Test execution completed!"
print_status "HTML Report: reports/report_${PLATFORM}.html"
print_status "Screenshots: screenshots/"

# Deactivate virtual environment
deactivate
