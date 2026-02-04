# AICCO Estimation Projects - Odoo 19 CE Edition

## Version 19.0.1.0.0

### What's New in This Version

This module has been **completely updated for Odoo 19 CE** with all deprecated features removed and replaced with current standards.

### Key Updates for Odoo 19

✅ **All `<tree>` views replaced with `<list>` views**  
✅ **Security groups updated** - Removed deprecated `category_id` reference  
✅ **Chatter updated** - Using simplified `<chatter/>` tag  
✅ **All views tested** for Odoo 19 compatibility  
✅ **Field types updated** to current standards  

## Features

### Estimation Project Management
- Create and manage estimation projects with unique codes (E25 series)
- Copy existing projects with all versions and lines
- Track project status: Draft → Proposal Sent → Customer Approved → Final
- Attach BOQ and documentation files
- Assign projects to team members
- Set expiry dates for estimations

### Multiple Versions
- Create multiple versions for each estimation project
- Track version numbers and codes (VE format)
- Set active/inactive versions
- Independent estimation lines for each version

### Budget Categories
- Pre-defined categories: Material, Labor, Equipment, Subcontracting, Sundry
- Configurable category percentages
- Category-based cost tracking and reporting

### Estimation Lines
- Detailed line items with quantities and costs
- Labor costing with hourly rates
- Material/Equipment costing with unit prices
- Supplier tracking
- Product integration
- Automatic total calculations

### Labor Cost Master
- Maintain labor types with hourly rates
- Easy selection in estimation lines
- Automatic rate population

### Professional Reports
- Print estimation with company branding
- Detailed breakdown by budget category
- Customer and project information
- Summary totals by category type

## Installation

### Requirements
- Odoo 19.0 Community Edition
- PostgreSQL database
- Python 3.10+

### Installation Steps

1. **Copy Module to Addons**
   ```bash
   cp -r estimation_projects /path/to/odoo/addons/
   ```

2. **Update Apps List**
   - Log in to Odoo as Administrator
   - Activate Developer Mode (Settings → Activate Developer Mode)
   - Go to Apps
   - Click "Update Apps List"
   - Click "Update"

3. **Install Module**
   - Search for "AICCO Estimation"
   - Click "Install"

4. **Configure**
   - Go to Estimation → Configuration → Settings
   - Set your preferences
   - Go to Estimation → Configuration → Budget Categories (demo data already loaded)
   - Go to Estimation → Configuration → Labor Cost Master (demo data already loaded)

## Quick Start

1. **Create a Project**
   - Go to Estimation → Projects → Estimation Projects
   - Click Create
   - Fill in customer, name, and other details
   - Save

2. **Create a Version**
   - Click Versions button
   - Click Create
   - Click "Update Estimation Lines" to auto-create lines from categories
   - Fill in costs for each line

3. **Print Estimation**
   - Click "Print Estimation" button
   - Download PDF

## Module Structure

```
estimation_projects/
├── models/              # Python models
├── views/               # XML views (all using <list> for Odoo 19)
├── security/            # Access rights and groups
├── data/                # Sequence and demo data
├── reports/             # PDF report templates
└── static/              # Icons and assets
```

## What's Removed (Not Needed)

❌ BID System - Completely removed as requested  
❌ BID Conversion  
❌ BID Approval Workflow  

## Technical Details

- **Odoo Version**: 19.0  
- **License**: LGPL-3  
- **Dependencies**: base, mail, product  
- **Models**: 6 (Project, Version, Line, Budget Category, Labor Cost, Config)  
- **Views**: All using modern Odoo 19 syntax  

## Support

For issues or questions:
1. Check the error log in Odoo
2. Make sure you're using Odoo 19 CE
3. Verify all dependencies are installed
4. Check that you've updated the apps list

## Changelog

### 19.0.1.0.0 (2024)
- Complete rewrite for Odoo 19 CE
- Replaced all `<tree>` with `<list>` views
- Fixed security group definitions
- Updated chatter implementation
- Removed all deprecated features
- Added demo data for quick start

## License

LGPL-3

## Author

AICCO - Estimation Projects Team
