-- phpMyAdmin SQL Dump
-- Complete Database for Stadium Ticket Booking System
-- Database: `stadiumbook`

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `stadiumbook`
--
CREATE DATABASE IF NOT EXISTS `stadiumbook` DEFAULT CHARACTER SET latin1 COLLATE latin1_swedish_ci;
USE `stadiumbook`;

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE IF NOT EXISTS `admin` (
  `uname` varchar(10) NOT NULL,
  `password` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`uname`, `password`) VALUES
('admin', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `regtb`
--

CREATE TABLE IF NOT EXISTS `regtb` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `gender` varchar(50) NOT NULL,
  `age` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` varchar(50) NOT NULL,
  `loc` varchar(50) NOT NULL,
  `address` varchar(50) NOT NULL,
  `uname` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Dumping sample data for table `regtb`
--

INSERT INTO `regtb` (`id`, `name`, `gender`, `age`, `email`, `phone`, `loc`, `address`, `uname`, `password`) VALUES
(1, 'John Doe', 'male', '25', 'john@example.com', '9876543210', 'Mumbai', '123 Main Street', 'john', 'john123');

-- --------------------------------------------------------

--
-- Table structure for table `stadium`
--

CREATE TABLE IF NOT EXISTS `stadium` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone` varchar(10) NOT NULL,
  `address` varchar(100) NOT NULL,
  `uname` varchar(10) NOT NULL,
  `password` varchar(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Dumping sample data for table `stadium`
--

INSERT INTO `stadium` (`id`, `name`, `email`, `phone`, `address`, `uname`, `password`) VALUES
(1, 'Wankhede Stadium', 'wankhede@stadium.com', '9876543211', 'Mumbai, Maharashtra', 'wankhede', 'wankhede'),
(2, 'Eden Gardens', 'eden@stadium.com', '9876543212', 'Kolkata, West Bengal', 'eden', 'eden123');

-- --------------------------------------------------------

--
-- Table structure for table `addseat` (MISSING TABLE - NOW ADDED)
--

CREATE TABLE IF NOT EXISTS `addseat` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `mname` varchar(100) NOT NULL,
  `date` varchar(50) NOT NULL,
  `sname` varchar(100) NOT NULL,
  `stype` varchar(50) NOT NULL,
  `seat` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `details` varchar(200) NOT NULL,
  `sid` varchar(50) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Dumping sample data for table `addseat`
--

INSERT INTO `addseat` (`id`, `mname`, `date`, `sname`, `stype`, `seat`, `price`, `details`, `sid`) VALUES
(1, 'India vs Australia', '2026-02-15', 'Wankhede Stadium', 'VIP', '50', '5000', 'Premium VIP Seating with AC', '1'),
(2, 'India vs England', '2026-03-20', 'Eden Gardens', 'General', '200', '500', 'General Seating', '2'),
(3, 'IPL Final 2026', '2026-05-25', 'Wankhede Stadium', 'Premium', '100', '3000', 'Premium Seating', '1');

-- --------------------------------------------------------

--
-- Table structure for table `booking`
--

CREATE TABLE IF NOT EXISTS `booking` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` varchar(50) NOT NULL,
  `sname` varchar(100) NOT NULL,
  `stype` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `date` varchar(50) NOT NULL,
  `seat` varchar(50) NOT NULL,
  `amount` varchar(50) NOT NULL,
  `uname` varchar(50) NOT NULL,
  `phone` varchar(50) NOT NULL,
  `address` varchar(100) NOT NULL,
  `status` varchar(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Sample booking data
--

INSERT INTO `booking` (`id`, `sid`, `sname`, `stype`, `price`, `date`, `seat`, `amount`, `uname`, `phone`, `address`, `status`) VALUES
(1, '1', 'Wankhede Stadium', 'VIP', '5000', '2026-02-15', '2', '10000', 'John Doe', '9876543210', '123 Main Street', '1');

-- --------------------------------------------------------

--
-- Table structure for table `booking1` (Parking Bookings)
--

CREATE TABLE IF NOT EXISTS `booking1` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` varchar(50) NOT NULL,
  `sname` varchar(100) NOT NULL,
  `stype` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `date` varchar(50) NOT NULL,
  `qty` varchar(50) NOT NULL,
  `amount` varchar(50) NOT NULL,
  `uname` varchar(50) NOT NULL,
  `phone` varchar(50) NOT NULL,
  `address` varchar(100) NOT NULL,
  `status` varchar(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

-- --------------------------------------------------------

--
-- Table structure for table `booking2` (Food Bookings)
--

CREATE TABLE IF NOT EXISTS `booking2` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` varchar(50) NOT NULL,
  `sname` varchar(100) NOT NULL,
  `stype` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `date` varchar(50) NOT NULL,
  `qty` varchar(50) NOT NULL,
  `amount` varchar(50) NOT NULL,
  `uname` varchar(50) NOT NULL,
  `phone` varchar(50) NOT NULL,
  `address` varchar(100) NOT NULL,
  `status` varchar(10) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

-- --------------------------------------------------------

--
-- Table structure for table `parking`
--

CREATE TABLE IF NOT EXISTS `parking` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sname` varchar(100) NOT NULL,
  `name` varchar(50) NOT NULL,
  `slot` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `details` varchar(200) NOT NULL,
  `sid` varchar(50) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Dumping sample data for table `parking`
--

INSERT INTO `parking` (`id`, `sname`, `name`, `slot`, `price`, `details`, `sid`) VALUES
(1, 'Wankhede Stadium', 'Two Wheeler', '50', '50', 'Two wheeler parking near Gate A', '1'),
(2, 'Wankhede Stadium', 'Four Wheeler', '100', '200', 'Four wheeler parking near Gate B', '1'),
(3, 'Eden Gardens', 'Two Wheeler', '30', '40', 'Two wheeler parking', '2');

-- --------------------------------------------------------

--
-- Table structure for table `food`
--

CREATE TABLE IF NOT EXISTS `food` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sname` varchar(100) NOT NULL,
  `name1` varchar(50) NOT NULL,
  `name` varchar(50) NOT NULL,
  `price` varchar(50) NOT NULL,
  `details` varchar(200) NOT NULL,
  `sid` varchar(50) NOT NULL,
  `filename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1;

--
-- Dumping sample data for table `food`
--

INSERT INTO `food` (`id`, `sname`, `name1`, `name`, `price`, `details`, `sid`, `filename`) VALUES
(1, 'Wankhede Stadium', 'Snacks', 'Popcorn', '100', 'Fresh Popcorn', '1', 'popcorn.jpg'),
(2, 'Wankhede Stadium', 'Drinks', 'Cold Drink', '80', 'Chilled Cold Drink', '1', 'colddrink.jpg'),
(3, 'Wankhede Stadium', 'Fast Food', 'Burger', '150', 'Veg/Non-Veg Burger', '1', 'burger.jpg'),
(4, 'Eden Gardens', 'Snacks', 'Samosa', '50', 'Hot Samosa', '2', 'samosa.jpg');

-- --------------------------------------------------------

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;