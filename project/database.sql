CREATE DATABASE  IF NOT EXISTS `silverpinelibdb` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `silverpinelibdb`;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: silverpinelibdb
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `assessment`
--

DROP TABLE IF EXISTS `assessment`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `assessment` (
  `assessment_id` int NOT NULL AUTO_INCREMENT,
  `item_id` int NOT NULL,
  `final_decision` varchar(20) DEFAULT NULL,
  `decision_reason` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`assessment_id`),
  KEY `item_id` (`item_id`),
  CONSTRAINT `assessment_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `assessment`
--

LOCK TABLES `assessment` WRITE;
/*!40000 ALTER TABLE `assessment` DISABLE KEYS */;
/*!40000 ALTER TABLE `assessment` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `assessment_participant`
--

DROP TABLE IF EXISTS `assessment_participant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `assessment_participant` (
  `assessment_id` int NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`assessment_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `assessment_participant_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `assessment_participant_ibfk_2` FOREIGN KEY (`assessment_id`) REFERENCES `assessment` (`assessment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `assessment_participant`
--

LOCK TABLES `assessment_participant` WRITE;
/*!40000 ALTER TABLE `assessment_participant` DISABLE KEYS */;
/*!40000 ALTER TABLE `assessment_participant` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `comments`
--

DROP TABLE IF EXISTS `comments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `comments` (
  `comment_id` int NOT NULL AUTO_INCREMENT,
  `assessment_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  `comm_text` text,
  `posted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`comment_id`),
  KEY `user_id` (`user_id`),
  KEY `assessment_id` (`assessment_id`),
  CONSTRAINT `comments_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `comments_ibfk_2` FOREIGN KEY (`assessment_id`) REFERENCES `assessment` (`assessment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `comments`
--

LOCK TABLES `comments` WRITE;
/*!40000 ALTER TABLE `comments` DISABLE KEYS */;
/*!40000 ALTER TABLE `comments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `community`
--

DROP TABLE IF EXISTS `community`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `community` (
  `community_id` int NOT NULL AUTO_INCREMENT,
  `com_name` varchar(150) NOT NULL,
  `region` varchar(100) NOT NULL,
  `language_group` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`community_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `community`
--

LOCK TABLES `community` WRITE;
/*!40000 ALTER TABLE `community` DISABLE KEYS */;
INSERT INTO `community` VALUES (1,'Wurundjeri','Melbourne, Yarra Valley and surrounding areas','Woiwurrung'),(2,'Noongar','Perth and south-west Western Australia','Noongar (Nyungar)'),(3,'Arrernte','Alice Springs and Central Australia','Central Arrernte, Eastern Arrernte'),(4,'Pitjantjatjara','Central Australian desert and APY Lands','Pitjantjatjara'),(5,'Kaurna','Adelaide Plains and surrounding regions','Kaurna'),(6,'Wiradjuri','Central New South Wales, including Dubbo, Bathurst and Wagga Wagga','Wiradjuri'),(7,'Gamilaraay','North-west NSW and southern Queensland','Gamilaraay (Kamilaroi)'),(8,'Tiwi','Bathurst Island and Melville Island','Tiwi'),(9,'Meriam','Mer (Murray Island) eastern Torres Strait','Meriam Mir');
/*!40000 ALTER TABLE `community` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cultural_protocol`
--

DROP TABLE IF EXISTS `cultural_protocol`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cultural_protocol` (
  `protocol_id` int NOT NULL AUTO_INCREMENT,
  `cul_name` varchar(100) NOT NULL,
  `cul_description` text,
  PRIMARY KEY (`protocol_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cultural_protocol`
--

LOCK TABLES `cultural_protocol` WRITE;
/*!40000 ALTER TABLE `cultural_protocol` DISABLE KEYS */;
/*!40000 ALTER TABLE `cultural_protocol` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item_community`
--

DROP TABLE IF EXISTS `item_community`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item_community` (
  `item_id` int NOT NULL,
  `community_id` int DEFAULT NULL,
  PRIMARY KEY (`item_id`),
  KEY `community_id` (`community_id`),
  CONSTRAINT `item_community_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`),
  CONSTRAINT `item_community_ibfk_2` FOREIGN KEY (`community_id`) REFERENCES `community` (`community_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item_community`
--

LOCK TABLES `item_community` WRITE;
/*!40000 ALTER TABLE `item_community` DISABLE KEYS */;
/*!40000 ALTER TABLE `item_community` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item_protocol`
--

DROP TABLE IF EXISTS `item_protocol`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item_protocol` (
  `item_id` int NOT NULL,
  `protocol_id` int DEFAULT NULL,
  PRIMARY KEY (`item_id`),
  KEY `protocol_id` (`protocol_id`),
  CONSTRAINT `item_protocol_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`),
  CONSTRAINT `item_protocol_ibfk_2` FOREIGN KEY (`protocol_id`) REFERENCES `cultural_protocol` (`protocol_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item_protocol`
--

LOCK TABLES `item_protocol` WRITE;
/*!40000 ALTER TABLE `item_protocol` DISABLE KEYS */;
/*!40000 ALTER TABLE `item_protocol` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `item_type`
--

DROP TABLE IF EXISTS `item_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `item_type` (
  `item_type_id` int NOT NULL AUTO_INCREMENT,
  `type_name` varchar(50) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`item_type_id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `item_type`
--

LOCK TABLES `item_type` WRITE;
/*!40000 ALTER TABLE `item_type` DISABLE KEYS */;
INSERT INTO `item_type` VALUES (1,'Book','2026-12-12 08:08:49','2026-12-12 08:08:49'),(2,'Article','2026-12-12 08:08:49','2026-12-12 08:08:49'),(3,'Artwork','2026-12-12 08:08:49','2026-12-12 08:08:49'),(4,'Photo','2026-12-12 08:08:49','2026-12-12 08:08:49'),(5,'Video','2026-12-12 08:08:49','2026-12-12 08:08:49'),(6,'Audio','2026-12-12 08:08:49','2026-12-12 08:08:49'),(7,'Manuscript','2026-12-12 08:08:49','2026-12-12 08:08:49'),(8,'Language preservation matreial','2026-12-12 08:08:49','2026-12-12 08:08:49');
/*!40000 ALTER TABLE `item_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `items`
--

DROP TABLE IF EXISTS `items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `items` (
  `item_id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(150) NOT NULL,
  `author` varchar(150) NOT NULL,
  `publish_date` date DEFAULT NULL,
  `item_description` text,
  `sensitiy_note` text,
  `type_name` varchar(50) NOT NULL,
  `com_name` varchar(150) NOT NULL,
  `language_group` varchar(100) DEFAULT NULL,
  `image_file` varchar(200) DEFAULT NULL,
  `access_level` varchar(20) NOT NULL,
  `review_status` varchar(20) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`item_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `items`
--

LOCK TABLES `items` WRITE;
/*!40000 ALTER TABLE `items` DISABLE KEYS */;
INSERT INTO `items` VALUES (1,'Indigenous Lands','Bevan White','2026-04-12','Publication detailing historical indigenous lands across Australian Continent','Item contains Aboriginal and/or Torres Strait Islander cultural material. Library members  should approach this content with respect and consideration for the cultural values, traditions and protocols of the represented communities.','Book','Wurundjeri','Woiwurrung','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(2,'Artists of Arnhem Land','Kim White','2022-10-23','Article profiling emerging Artists from Arnhem land','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Article','Noongar','Noongar (Nyungar)','','','','2026-12-12 08:28:37','2026-12-12 08:28:37'),(3,'My Land','Larissa Neerven','1975-04-12','Short film depicting changing face of Tennant Creek','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Video','Arrernte','Central Arrernte, Eastern Arrernte','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(4,'Katherine Gorge - a history','Amber Kway','1999-10-06','Publication detailing historical use of Katherine Gorge from 1900\'s to 2020','This item contains historical descriptions, terminology or perspectives that may be considered outdated, inappropriate or offensive today.\nThe material has been retained for historical and educational purposes and does not  reflect the values or views of the library','Book','Pitjantjatjara','Pitjantjatjara','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(5,'Track to Cape York','Jared Thomas','2019-08-04','Short film  covering  overland trek from Darwin to Cape York','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Video','Kaurna','Kaurna','','','','2026-12-12 08:28:37','2026-12-12 08:28:37'),(6,'Languages of Katherine','Kirlie Saunders','2025-08-04','Publication detailing the past and present indigenous languages of Katherine','This item may contain sacred, ceremonial or culturally restricted knowledge.\nAccess may be subject to specific cultural protocols and permissions determined by the relevant Aboriginal or Torres Strait Islander community.','Book','Wiradjuri','Wiradjuri','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(7,'Songs of Dreamtime','Jessica Mauboy','2023-07-17','Recording of traditional songs','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Audio','Gamilaraay','Gamilaraay (Kamilaroi)','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(8,'Rivers','Emily Kame','2022-01-02','Contemporary painting of rivers from East Arnhem Land','This artwork may contain culturally restricted ceremonial information','Artwork','Tiwi','Tiwi','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(9,'My Mob','Mawalan Bell','2021-02-03','Charcoal drawing of artist\'s family','This artwork may contain culturally restricted ceremonial information','Artwork','Meriam','Meriam Mir','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(10,'Stormbird','Gondwana Indigenous Children\'s Choir','2020-10-23','Recording of Yidinji song ','Item contains Aboriginal and/or Torres Strait Islander cultural material. Library members  should approach this content with respect and consideration for the cultural values, traditions and protocols of the represented communities.','Audio','Meriam','Meriam Mir','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(11,'Dark Emu','Bruce Pascoe','2006-05-20','Examines historical accounts of Aboriginal land management, agriculture and food production, challenging conventional interpretations of pre-colonial Australian history.','This item may contain cultural knowledge traditionally restricted to particular members of an Aboriginal or Torres Strait Islander community.\nAccess is subject to consultation with, and approval from, the appropriate cultural representatives.','Language preservation material','Gamilaraay','Gamilaraay (Kamilaroi)','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(12,'The Yield','Tara June Winch','2015-04-01','A Wiradjuri family\'s story of returning to Country, reconnecting with cultural heritage and preserving ancestral language through the written memories of an Elder.','This item may contain cultural knowledge traditionally restricted to particular members of an Aboriginal or Torres Strait Islander community.\nAccess is subject to consultation with, and approval from, the appropriate cultural representatives.','Manuscript','Tiwi','Tiwi','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(13,'Elder Voices','Alexis Wright','2005-08-12','Historical recollections of personal reflections on changing periods across Indigenous Australia','This item contains references to historical events that may cause distress, including colonisation, forced removal from Country, discrimination or the experiences of the Stolen Generations.\nLibrary members are encouraged to engage with this material respectfully and with an understanding of its historical and cultural significance','Language preservation material','Pitjantjatjara','Pitjantjatjara','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(14,'We Come with This Place','Debra Dank','2018-02-03','A deeply personal account of Gudanji Country, family relationships, cultural knowledge and the enduring connections between people, history and land.','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Book','Kaurna','Kaurna','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(15,'Too Much Lip','Melissa Lucashenko','2004-03-23','A story about Kerry Salter\'s return to her hometown, where family tensions, cultural identity and the fight to protect ancestral land become central to her journey.','This item contains traditional knowledge, cultural expressions or information associated with Aboriginal or Torres Strait Islander peoples.\nCultural ownership and associated rights remain with the relevant Traditional Owners, knowledge holders or communities.\nReproduction, distribution or reuse may require appropriate cultural permissions.','Photo','Wiradjuri','Woiwurrung','','','','2026-12-12 08:21:14','2026-12-12 08:21:14'),(16,'Learning language from our Elders','Kirli Saunders','2019-01-19','Language history as told by Indigenous Australian community leaders','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Language preservation material','Noongar','Noongar (Nyungar)','','','','2026-12-12 08:21:14','2026-12-12 08:21:14');
/*!40000 ALTER TABLE `items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `permissions`
--

DROP TABLE IF EXISTS `permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `permissions` (
  `permission_id` int NOT NULL AUTO_INCREMENT,
  `perm_name` varchar(100) NOT NULL,
  `perm_descr` varchar(150) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`permission_id`),
  UNIQUE KEY `perm_name` (`perm_name`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `permissions`
--

LOCK TABLES `permissions` WRITE;
/*!40000 ALTER TABLE `permissions` DISABLE KEYS */;
INSERT INTO `permissions` VALUES (1,'view item','View library collection item','2026-12-15 10:33:00','2026-12-15 10:33:00'),(2,'create item','Create library collection item','2026-12-15 10:35:05','2026-12-15 10:35:05'),(3,'edit item','Edit library collection item','2026-12-15 10:35:05','2026-12-15 10:35:05'),(4,'delete item  ','Delete library item ','2026-12-15 10:35:05','2026-12-15 10:35:05'),(5,'amend item mdata','amend library item metadata','2026-12-15 10:35:05','2026-12-15 10:35:05'),(6,'view users','View individual system users','2026-12-15 10:35:05','2026-12-15 10:35:05'),(7,'create user','Create individual system users','2026-12-15 10:35:05','2026-12-15 10:35:05'),(8,'update user','Update individual user profile','2026-12-15 10:35:05','2026-12-15 10:35:05'),(9,'delete user','Delete individual user profile','2026-12-15 10:35:05','2026-12-15 10:35:05'),(10,'assign user role','Assign user role to individual library user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(11,'view user roles','View all available user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(12,'amend user roles','Amend user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(13,'create user roles','Create user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(14,'delete user roles','Delete user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(15,'view access request','View item access request from user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(16,'amend user access ','Update item access request from user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(17,'add comments','add comments to item review workflow','2026-12-15 10:35:05','2026-12-15 10:35:05'),(18,'approve/decline user access','Approve/decline user access request','2026-12-15 10:35:05','2026-12-15 10:35:05'),(19,'submit access request','User submitted request to access restricted item','2026-12-15 10:35:05','2026-12-15 10:35:05'),(20,'search item','search library collection items','2026-12-15 11:02:36','2026-12-15 11:02:36');
/*!40000 ALTER TABLE `permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `role_permissions`
--

DROP TABLE IF EXISTS `role_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `role_permissions` (
  `role_id` int NOT NULL,
  `permission_id` int NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`role_id`,`permission_id`),
  KEY `fk_permission` (`permission_id`),
  CONSTRAINT `fk_permission` FOREIGN KEY (`permission_id`) REFERENCES `permissions` (`permission_id`),
  CONSTRAINT `fk_role` FOREIGN KEY (`role_id`) REFERENCES `user_roles` (`role_id`),
  CONSTRAINT `role_permissions_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `user_roles` (`role_id`),
  CONSTRAINT `role_permissions_ibfk_2` FOREIGN KEY (`permission_id`) REFERENCES `permissions` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `role_permissions`
--

LOCK TABLES `role_permissions` WRITE;
/*!40000 ALTER TABLE `role_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `role_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_roles`
--

DROP TABLE IF EXISTS `user_roles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_roles` (
  `role_id` int NOT NULL AUTO_INCREMENT,
  `role_name` varchar(50) NOT NULL,
  `role_descr` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`role_id`),
  UNIQUE KEY `role_name` (`role_name`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_roles`
--

LOCK TABLES `user_roles` WRITE;
/*!40000 ALTER TABLE `user_roles` DISABLE KEYS */;
INSERT INTO `user_roles` VALUES (1,'Admin','System Amdinistrator'),(2,'Public','General Public and Library Members'),(3,'Community Reviewer/Elder','Traditional Owner/Elder of Indigenous communities'),(4,'Library Staff','Library staff repsonsible for library items ');
/*!40000 ALTER TABLE `user_roles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(100) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `email` varchar(100) NOT NULL,
  `role_name` varchar(50) NOT NULL,
  `isActive` tinyint(1) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`),
  KEY `role_name` (`role_name`),
  CONSTRAINT `users_ibfk_1` FOREIGN KEY (`role_name`) REFERENCES `user_roles` (`role_name`),
  CONSTRAINT `users_chk_1` CHECK (regexp_like(`Email`,_utf8mb4'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$'))
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'James Smith','0','jsmith@gmail.com','Admin',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(2,'Sarah Black','0','sarah.black@bigpond.com','Public',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(3,'Clay Thompson','0','Cthom@icloud.com','Community Reviewer/Elder',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(4,'Jerry Roberts','0','Robertj@optus.com.au','Library Staff',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(5,'Peta Jackson','0','Jacko@reece.com.au','Public',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(6,'Carly Simon','0','Carly333@icloud.com','Library Staff',1,'2026-12-12 08:03:59','2026-12-12 08:03:59'),(7,'Olivia Parker','0','Parkes@telstra.com.au','Community Reviewer/Elder',1,'2026-12-12 08:03:59','2026-12-12 08:03:59');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `view_request`
--

DROP TABLE IF EXISTS `view_request`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `view_request` (
  `request_id` int NOT NULL AUTO_INCREMENT,
  `item_id` int NOT NULL,
  `user_id` int NOT NULL,
  `purpose` text,
  `visit_date` datetime DEFAULT NULL,
  `view_status` varchar(20) DEFAULT NULL,
  `submitted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`request_id`),
  KEY `item_id` (`item_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `view_request_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`),
  CONSTRAINT `view_request_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `view_request`
--

LOCK TABLES `view_request` WRITE;
/*!40000 ALTER TABLE `view_request` DISABLE KEYS */;
/*!40000 ALTER TABLE `view_request` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-17 20:32:29


-- v03: everything above is v02 unchanged. everything below adds the data and columns the website needs
-- (item access levels, protocols, test user passwords, request decision columns, sample requests and comments)
USE silverpinelibdb;
ALTER TABLE item_protocol MODIFY protocol_id INT NOT NULL, DROP PRIMARY KEY, ADD PRIMARY KEY (item_id, protocol_id);
ALTER TABLE view_request ADD COLUMN decided_by_user_id INT NULL, ADD COLUMN decided_at DATETIME NULL, ADD COLUMN decision_note TEXT NULL, ADD CONSTRAINT view_request_ibfk_3 FOREIGN KEY (decided_by_user_id) REFERENCES users (user_id);
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (1, 'Images of deceased persons', 'Images of deceased persons');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (2, 'Restricted gender knowledge', 'Restricted gender knowledge');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (3, 'Elder approval required', 'Elder approval required');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (4, 'Community consultation', 'Community consultation');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (5, 'Names withheld', 'Names withheld');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (6, 'Sensitive location details', 'Sensitive location details');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (7, 'Seasonal restriction', 'Seasonal restriction');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (8, 'No reproduction', 'No reproduction');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (9, 'Family permission', 'Family permission');
INSERT INTO cultural_protocol (protocol_id, cul_name, cul_description) VALUES (10, 'Educational use only', 'Educational use only');
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=1;
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=2;
UPDATE items SET access_level='Private', review_status='Under review' WHERE item_id=3;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (3, 1);
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=4;
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=5;
UPDATE items SET access_level='Restricted', review_status='Reviewed' WHERE item_id=6;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (6, 3);
INSERT INTO item_protocol (item_id, protocol_id) VALUES (6, 4);
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=7;
UPDATE items SET access_level='Restricted', review_status='Reviewed' WHERE item_id=8;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (8, 2);
UPDATE items SET access_level='Restricted', review_status='Pending' WHERE item_id=9;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (9, 9);
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=10;
UPDATE items SET access_level='Restricted', review_status='Reviewed' WHERE item_id=11;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (11, 4);
INSERT INTO item_protocol (item_id, protocol_id) VALUES (11, 10);
UPDATE items SET access_level='Restricted', review_status='Under review' WHERE item_id=12;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (12, 3);
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=13;
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=14;
UPDATE items SET access_level='Restricted', review_status='Reviewed' WHERE item_id=15;
INSERT INTO item_protocol (item_id, protocol_id) VALUES (15, 8);
UPDATE items SET access_level='Public', review_status='Reviewed' WHERE item_id=16;
UPDATE users SET password_hash='scrypt:32768:8:1$AiyBMewzwzPy2A38$169a502ee9d3d34ae1b62ec66d675b56453158239448235f1909f39f7a02db6b87f2a087c194827c97d2b43e14f7e8bba4a39264e33ce23a9e8acf30e6d24531';
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at) VALUES (1,6,2,'Research for a community language project.','2026-12-20','Pending','2026-12-14',NULL,NULL);
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at) VALUES (2,11,5,'Reading for a university essay.','2026-12-18','Approved','2026-12-12',3,'2026-12-12');
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at) VALUES (3,15,2,'Personal interest.','2026-12-19','Rejected','2026-12-10',7,'2026-12-10');
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at) VALUES (4,8,5,'Art history assignment.','2026-12-22','Pending','2026-12-15',NULL,NULL);
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at) VALUES (5,12,2,'Comparing oral histories for a school project.','2026-12-21','Approved','2026-12-13',1,'2026-12-13');
INSERT INTO assessment (assessment_id, item_id) VALUES (1, 6);
INSERT INTO comments (assessment_id, user_id, comm_text, posted_at) VALUES (1, 3, 'Awaiting community consultation.', '2026-12-10 16:00:00');
INSERT INTO comments (assessment_id, user_id, comm_text, posted_at) VALUES (1, 4, 'Consultation request sent to community.', '2026-12-11 10:05:00');
INSERT INTO assessment (assessment_id, item_id) VALUES (2, 9);
INSERT INTO comments (assessment_id, user_id, comm_text, posted_at) VALUES (2, 6, 'Family permission still to be confirmed.', '2026-12-12 09:30:00');
