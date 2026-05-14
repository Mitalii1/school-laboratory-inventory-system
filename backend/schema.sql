CREATE DATABASE IF NOT EXISTS school_lab_inventory;
USE school_lab_inventory;

CREATE TABLE IF NOT EXISTS equipment (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  category VARCHAR(50) NOT NULL,
  description TEXT,
  quantity_total INT NOT NULL DEFAULT 0,
  quantity_in_use INT NOT NULL DEFAULT 0,
  unit VARCHAR(30) NOT NULL DEFAULT 'pieces',
  cost DECIMAL(10,2) NULL,
  date_added DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  lab VARCHAR(30) NOT NULL,
  condition_status VARCHAR(20) NOT NULL DEFAULT 'New',
  assigned_to VARCHAR(120) NULL,
  low_stock_threshold INT NOT NULL DEFAULT 2,
  maintenance_notes TEXT,
  is_deprecated TINYINT(1) NOT NULL DEFAULT 0,
  last_edited_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  last_edited_by VARCHAR(120) NOT NULL DEFAULT 'Teacher'
);
