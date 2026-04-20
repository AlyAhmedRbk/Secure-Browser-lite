CREATE DATABASE securebrowse_lite;
CREATE USER 'securebrowse_user'@'localhost' IDENTIFIED BY 'YourStrongPassword123!';
GRANT ALL PRIVILEGES ON securebrowse_lite.* TO 'securebrowse_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;