-- Silverpine Library database. creates the database, then the tables and data, then the extra bits the website needs
CREATE DATABASE IF NOT EXISTS `silverpinelibdb` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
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
  `access_level` varchar(20) DEFAULT NULL,
  `decision_reason` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`assessment_id`),
  KEY `item_id` (`item_id`),
  CONSTRAINT `assessment_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `assessment`
--

LOCK TABLES `assessment` WRITE;
/*!40000 ALTER TABLE `assessment` DISABLE KEYS */;
INSERT INTO `assessment` VALUES (1,1,'Public','Content appropriate for public access','2026-12-18 05:11:16','2026-12-18 05:11:16'),(2,2,'Under review',NULL,'2026-12-18 05:11:16','2026-12-18 05:11:16'),(3,3,'Public','Content appropriate for public access','2026-12-18 05:11:16','2026-12-18 05:11:16'),(4,4,'Under review',NULL,'2026-12-18 05:11:16','2026-12-18 05:11:16'),(5,5,'Restricted','Historical details of significant ancestral experiences','2026-12-18 05:11:16','2026-12-18 05:11:16'),(6,6,'Public','Content appropriate for public access','2026-12-18 05:11:16','2026-12-18 05:11:16'),(7,7,'Public','Content appropriate for public access','2026-12-18 05:11:16','2026-12-18 05:11:16'),(8,8,'Public','Content appropriate for public access','2026-12-18 05:11:16','2026-12-18 05:11:16'),(9,9,'Restricted','Content includes material relating to death of significant cultural ancestors','2026-12-18 05:11:16','2026-12-18 05:13:32'),(10,10,'Public','Content appropriate for public access','2026-12-18 05:13:32','2026-12-18 06:28:01'),(11,11,'Restricted','Content refers to historical trauma events','2026-12-18 05:13:32','2026-12-18 05:13:32'),(12,12,'Public','Content appropriate for public access','2026-12-18 05:13:32','2026-12-18 05:13:32'),(13,13,'Restricted','Content includes reference to past indigenous leaders','2026-12-18 05:13:32','2026-12-18 05:13:32'),(14,14,'Under review',NULL,'2026-12-18 05:13:32','2026-12-18 05:13:32'),(15,15,'Public','Content appropriate for public access','2026-12-18 05:13:32','2026-12-18 05:13:32'),(16,16,'Public','Content appropriate for public access','2026-12-18 05:13:32','2026-12-18 05:13:32');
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
  PRIMARY KEY (`assessment_id`,`user_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `assessment_participant_ibfk_1` FOREIGN KEY (`assessment_id`) REFERENCES `assessment` (`assessment_id`),
  CONSTRAINT `assessment_participant_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `assessment_participant`
--

LOCK TABLES `assessment_participant` WRITE;
/*!40000 ALTER TABLE `assessment_participant` DISABLE KEYS */;
INSERT INTO `assessment_participant` VALUES (5,1),(10,1),(15,1),(1,3),(2,3),(3,3),(5,3),(6,3),(7,3),(8,3),(13,3),(14,3),(15,3),(16,3),(1,7),(4,7),(5,7),(9,7),(10,7),(11,7),(12,7),(16,7);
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
  `posted_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`comment_id`),
  KEY `user_id` (`user_id`),
  KEY `assessment_id` (`assessment_id`),
  CONSTRAINT `comments_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `comments_ibfk_2` FOREIGN KEY (`assessment_id`) REFERENCES `assessment` (`assessment_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `comments`
--

LOCK TABLES `comments` WRITE;
/*!40000 ALTER TABLE `comments` DISABLE KEYS */;
INSERT INTO `comments` VALUES (1,1,3,'No need for restriction','2026-12-18 17:17:40'),(2,2,3,'Reviewing content','2026-12-18 17:17:40'),(3,3,3,'No need for restriction','2026-12-18 17:17:40'),(4,4,3,'Reviewing content','2026-12-18 17:17:40'),(5,5,7,'Should not be made Public due to ancestor reference','2026-12-18 17:03:39'),(6,5,3,'Agree to be Restricted','2026-12-18 17:03:39'),(7,6,3,'No need for restriction','2026-12-18 17:18:24'),(8,7,3,'No need for restriction','2026-12-18 17:18:24'),(9,8,3,'No need for restriction','2026-12-18 17:18:24'),(10,9,7,'Restricted due to ancestorial imagery','2026-12-18 17:20:53'),(11,9,1,'Query images of ancestors','2026-12-18 17:20:53'),(12,10,7,'Restricted due to imagery of past elder','2026-12-18 17:20:53'),(13,11,7,'Not be made public due to ancestor reference','2026-12-18 17:20:53'),(14,12,7,'No need for restriction','2026-12-18 17:20:53'),(15,13,3,'Not be made public due to ancestor reference','2026-12-18 17:20:53'),(16,14,3,'Reviewing content','2026-12-18 17:20:53'),(17,15,3,'No need for restriction','2026-12-18 17:20:53'),(18,16,7,'No need for restriction','2026-12-18 17:20:53'),(19,16,3,'Agree not to be restricted','2026-12-18 17:20:53');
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
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cultural_protocol`
--

LOCK TABLES `cultural_protocol` WRITE;
/*!40000 ALTER TABLE `cultural_protocol` DISABLE KEYS */;
INSERT INTO `cultural_protocol` VALUES (1,'Deceased Persons','Contains names, images or voices of deceased persons'),(2,'Sensitive Content','Contains material of sensitive nature'),(3,'Ceremonial Knowledge','Depicts/describes ceremonies, rituals or cultural practises'),(4,'Ancestral Knowledge','Contains knowldge associated with ancestors or ancestral traditions'),(5,'Historical Trauma','Contains potenially distressing historical accounts'),(6,'Offensive Historical Language','Contains historical terminology/representations that may be offensive'),(7,'Sorry Business','Material relates to death, mourning or other sensitive experiences');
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
INSERT INTO `item_community` VALUES (1,1),(2,2),(16,2),(3,3),(4,4),(13,4),(5,5),(14,5),(6,6),(15,6),(7,7),(11,7),(8,8),(12,8),(9,9),(10,9);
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
  `protocol_id` int NOT NULL,
  PRIMARY KEY (`item_id`,`protocol_id`),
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
INSERT INTO `item_protocol` VALUES (11,1),(1,2),(2,2),(4,2),(5,2),(7,2),(9,2),(10,2),(13,2),(14,2),(6,3),(12,3),(16,3),(6,4),(12,4),(16,4),(3,5),(8,5),(12,5),(3,6),(8,6),(15,7);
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
  `sensitivity_note` text,
  `type_name` varchar(50) NOT NULL,
  `community_id` int DEFAULT NULL,
  `com_name` varchar(150) NOT NULL,
  `language_group` varchar(100) DEFAULT NULL,
  `image_file` varchar(200) DEFAULT NULL,
  `access_level` varchar(20) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`item_id`),
  KEY `fk_comm_id` (`community_id`),
  CONSTRAINT `fk_comm_id` FOREIGN KEY (`community_id`) REFERENCES `community` (`community_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `items`
--

LOCK TABLES `items` WRITE;
/*!40000 ALTER TABLE `items` DISABLE KEYS */;
INSERT INTO `items` VALUES (1,'Indigenous Lands','Bevan White','2026-04-12','Publication detailing historical indigenous lands across Australian Continent','Item contains Aboriginal and/or Torres Strait Islander cultural material. Library members  should approach this content with respect and consideration for the cultural values, traditions and protocols of the represented communities.','Book',1,'Wurundjeri','Woiwurrung','image01.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(2,'Artists of Arnhem Land','Kim White','2022-10-23','Article profiling emerging Artists from Arnhem land','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Article',2,'Noongar','Noongar (Nyungar)','image02.jpg','Under review','2026-12-12 08:28:37','2026-12-18 05:38:35'),(3,'My Land','Larissa Neerven','1975-04-12','Short film depicting changing face of Tennant Creek','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Video',3,'Arrernte','Central Arrernte, Eastern Arrernte','image03.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(4,'Katherine Gorge - a history','Amber Kway','1999-10-06','Publication detailing historical use of Katherine Gorge from 1900\'s to 2020','This item contains historical descriptions, terminology or perspectives that may be considered outdated, inappropriate or offensive today.\nThe material has been retained for historical and educational purposes and does not  reflect the values or views of the library','Book',4,'Pitjantjatjara','Pitjantjatjara','image04.jpg','Under review','2026-12-12 08:21:14','2026-12-18 05:38:35'),(5,'Track to Cape York','Jared Thomas','2019-08-04','Short film  covering  overland trek from Darwin to Cape York','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Video',5,'Kaurna','Kaurna','image05.jpg','Restricted','2026-12-12 08:28:37','2026-12-18 05:38:35'),(6,'Languages of Katherine','Kirlie Saunders','2025-08-04','Publication detailing the past and present indigenous languages of Katherine','This item may contain sacred, ceremonial or culturally restricted knowledge.\nAccess may be subject to specific cultural protocols and permissions determined by the relevant Aboriginal or Torres Strait Islander community.','Book',6,'Wiradjuri','Wiradjuri','image06.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(7,'Songs of Dreamtime','Jessica Mauboy','2023-07-17','Recording of traditional songs','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Audio',7,'Gamilaraay','Gamilaraay (Kamilaroi)','image07.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(8,'Rivers','Emily Kame','2022-01-02','Contemporary painting of rivers from East Arnhem Land','This artwork may contain culturally restricted ceremonial information','Artwork',8,'Tiwi','Tiwi','image08.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(9,'My Mob','Mawalan Bell','2021-02-03','Charcoal drawing of artist\'s family','This artwork may contain culturally restricted ceremonial information','Artwork',9,'Meriam','Meriam Mir','image09.jpg','Restricted','2026-12-12 08:21:14','2026-12-18 05:38:35'),(10,'Stormbird','Gondwana Indigenous Children\'s Choir','2020-10-23','Recording of Yidinji song ','Item contains Aboriginal and/or Torres Strait Islander cultural material. Library members  should approach this content with respect and consideration for the cultural values, traditions and protocols of the represented communities.','Audio',9,'Meriam','Meriam Mir','image10.jpg','Public','2026-12-12 08:21:14','2026-12-18 06:28:45'),(11,'Dark Emu','Bruce Pascoe','2006-05-20','Examines historical accounts of Aboriginal land management, agriculture and food production, challenging conventional interpretations of pre-colonial Australian history.','This item may contain cultural knowledge traditionally restricted to particular members of an Aboriginal or Torres Strait Islander community.\nAccess is subject to consultation with, and approval from, the appropriate cultural representatives.','Language preservation material',7,'Gamilaraay','Gamilaraay (Kamilaroi)','image11.jpg','Restricted','2026-12-12 08:21:14','2026-12-18 05:38:35'),(12,'The Yield','Tara June Winch','2015-04-01','A Wiradjuri family\'s story of returning to Country, reconnecting with cultural heritage and preserving ancestral language through the written memories of an Elder.','This item may contain cultural knowledge traditionally restricted to particular members of an Aboriginal or Torres Strait Islander community.\nAccess is subject to consultation with, and approval from, the appropriate cultural representatives.','Manuscript',8,'Tiwi','Tiwi','image12.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(13,'Elder Voices','Alexis Wright','2005-08-12','Historical recollections of personal reflections on changing periods across Indigenous Australia','This item contains references to historical events that may cause distress, including colonisation, forced removal from Country, discrimination or the experiences of the Stolen Generations.\nLibrary members are encouraged to engage with this material respectfully and with an understanding of its historical and cultural significance','Language preservation material',4,'Pitjantjatjara','Pitjantjatjara','image13,jpg','Restricted','2026-12-12 08:21:14','2026-12-18 05:38:35'),(14,'We Come with This Place','Debra Dank','2018-02-03','A deeply personal account of Gudanji Country, family relationships, cultural knowledge and the enduring connections between people, history and land.','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Book',5,'Kaurna','Kaurna','image14.jpg','Under review','2026-12-12 08:21:14','2026-12-18 05:38:35'),(15,'Too Much Lip','Melissa Lucashenko','2004-03-23','A story about Kerry Salter\'s return to her hometown, where family tensions, cultural identity and the fight to protect ancestral land become central to her journey.','This item contains traditional knowledge, cultural expressions or information associated with Aboriginal or Torres Strait Islander peoples.\nCultural ownership and associated rights remain with the relevant Traditional Owners, knowledge holders or communities.\nReproduction, distribution or reuse may require appropriate cultural permissions.','Photo',6,'Wiradjuri','Woiwurrung','image15.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35'),(16,'Learning language from our Elders','Kirli Saunders','2019-01-19','Language history as told by Indigenous Australian community leaders','Aboriginal and Torres Strait Islander users are advised that this item may contain images, names, voices or references to people who have passed away.','Language preservation material',2,'Noongar','Noongar (Nyungar)','iamge16.jpg','Public','2026-12-12 08:21:14','2026-12-18 05:38:35');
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
INSERT INTO `permissions` VALUES (1,'view item','View library collection item','2026-12-15 10:33:00','2026-12-15 10:33:00'),(2,'create item','Create library collection item','2026-12-15 10:35:05','2026-12-15 10:35:05'),(3,'edit item','Edit library collection item','2026-12-15 10:35:05','2026-12-15 10:35:05'),(4,'delete item  ','Delete library item ','2026-12-15 10:35:05','2026-12-15 10:35:05'),(5,'amend item mdata','amend library item metadata','2026-12-15 10:35:05','2026-12-15 10:35:05'),(6,'view users','View individual system users','2026-12-15 10:35:05','2026-12-15 10:35:05'),(7,'create user','Create individual system users','2026-12-15 10:35:05','2026-12-15 10:35:05'),(8,'update user','Update individual user profile','2026-12-15 10:35:05','2026-12-15 10:35:05'),(9,'delete user','Delete individual user profile','2026-12-15 10:35:05','2026-12-15 10:35:05'),(10,'assign user role','Assign user role to individual library user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(11,'view user roles','View all available user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(12,'amend user roles','Amend user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(13,'create user roles','Create user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(14,'delete user roles','Delete user role types','2026-12-15 10:35:05','2026-12-15 10:35:05'),(15,'view access request','View item access request from user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(16,'amend user access ','Update item access request from user','2026-12-15 10:35:05','2026-12-15 10:35:05'),(17,'add comments','add comments to item review workflow','2026-12-15 10:35:05','2026-12-15 10:35:05'),(18,'approve/decline user access','Approve/decline user access request','2026-12-15 10:35:05','2026-12-15 10:35:05'),(19,'submit access request','User submitted request to access restricted item','2026-12-15 10:35:05','2026-12-15 10:35:05');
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
INSERT INTO `role_permissions` VALUES (1,1,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,2,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,3,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,4,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,5,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,6,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,7,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,8,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,9,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,10,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,11,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,12,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,13,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,14,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,15,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,16,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,17,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(1,19,'2026-12-18 00:27:16','2026-12-18 00:27:16'),(2,1,'2026-12-18 00:21:04','2026-12-18 00:21:04'),(2,19,'2026-12-18 00:21:04','2026-12-18 00:21:04'),(3,1,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(3,3,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(3,5,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(3,15,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(3,16,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(3,17,'2026-12-18 00:22:44','2026-12-18 00:22:44'),(4,1,'2026-12-18 00:23:46','2026-12-18 00:23:46'),(4,2,'2026-12-18 00:23:46','2026-12-18 00:23:46'),(4,3,'2026-12-18 00:23:46','2026-12-18 00:23:46'),(4,5,'2026-12-18 00:23:46','2026-12-18 00:23:46'),(4,15,'2026-12-18 00:23:46','2026-12-18 00:23:46');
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
  `pw_updated` timestamp NULL DEFAULT NULL,
  `email` varchar(100) NOT NULL,
  `role_id` int DEFAULT NULL,
  `role_name` varchar(50) NOT NULL,
  `isActive` tinyint(1) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`),
  KEY `fk_users_role` (`role_id`),
  KEY `fk_users_rolename` (`role_name`),
  CONSTRAINT `fk_users_role` FOREIGN KEY (`role_id`) REFERENCES `user_roles` (`role_id`),
  CONSTRAINT `fk_users_rolename` FOREIGN KEY (`role_name`) REFERENCES `user_roles` (`role_name`),
  CONSTRAINT `users_ibfk_1` FOREIGN KEY (`role_name`) REFERENCES `user_roles` (`role_name`),
  CONSTRAINT `users_chk_1` CHECK (regexp_like(`email`,_utf8mb4'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$'))
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'James Smith','0',NULL,'jsmith@gmail.com',1,'Admin',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(2,'Sarah Black','0',NULL,'sarah.black@bigpond.com',2,'Public',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(3,'Clay Thompson','0',NULL,'Cthom@icloud.com',3,'Community Reviewer/Elder',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(4,'Jerry Roberts','0',NULL,'Robertj@optus.com.au',4,'Library Staff',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(5,'Peta Jackson','0',NULL,'Jacko@reece.com.au',2,'Public',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(6,'Carly Simon','0',NULL,'Carly333@icloud.com',4,'Library Staff',1,'2026-12-12 08:03:59','2026-12-18 00:31:26'),(7,'Olivia Parker','0',NULL,'Parkes@telstra.com.au',3,'Community Reviewer/Elder',1,'2026-12-12 08:03:59','2026-12-18 00:31:26');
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
  `submitted_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`request_id`),
  KEY `item_id` (`item_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `view_request_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `items` (`item_id`),
  CONSTRAINT `view_request_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `view_request`
--

LOCK TABLES `view_request` WRITE;
/*!40000 ALTER TABLE `view_request` DISABLE KEYS */;
INSERT INTO `view_request` VALUES (1,5,2,'Authored by close family member','2026-12-18 00:00:00','Review','2026-12-18 17:38:16'),(2,9,5,'Tertiary assignment','2026-12-18 00:00:00','Review','2026-12-18 17:38:16');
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

-- Dump completed on 2026-12-18 17:40:30

-- ---------------------------------------------------------------------------
-- everything above is the team database (v04) unchanged. everything below adds what the website needs:
-- request decision columns, test passwords (all 'password') and three more access requests with decisions
-- ---------------------------------------------------------------------------
USE `silverpinelibdb`;
ALTER TABLE view_request ADD COLUMN decided_by_user_id INT NULL, ADD COLUMN decided_at DATETIME NULL, ADD COLUMN decision_note TEXT NULL, ADD CONSTRAINT view_request_ibfk_3 FOREIGN KEY (decided_by_user_id) REFERENCES users (user_id);
UPDATE users SET password_hash='scrypt:32768:8:1$AiyBMewzwzPy2A38$169a502ee9d3d34ae1b62ec66d675b56453158239448235f1909f39f7a02db6b87f2a087c194827c97d2b43e14f7e8bba4a39264e33ce23a9e8acf30e6d24531';
UPDATE view_request SET view_status='Pending' WHERE view_status='Review';
INSERT INTO view_request (request_id,item_id,user_id,purpose,visit_date,view_status,submitted_at,decided_by_user_id,decided_at,decision_note) VALUES
 (3,11,2,'Reading Dark Emu for a university essay.','2026-12-10','Approved','2026-12-05 10:00:00',3,'2026-12-06 09:30:00','Approved for reading at the library.'),
 (4,13,5,'Personal interest.','2026-12-12','Rejected','2026-12-06 14:15:00',7,'2026-12-07 11:00:00','These recordings are for community members only.'),
 (5,11,5,'Reading for a school project.','2026-12-14','Approved','2026-12-07 08:45:00',1,'2026-12-08 10:20:00','Approved for supervised viewing.');
-- the pictures in project/static/img are named "image 1.jpg" to "image 10.jpg" (10 pictures for 16 items).
-- the 9 public items get pictures first so guests see them all, image 10 goes to item 5, the rest show the grey placeholder
UPDATE items SET image_file = CASE item_id
  WHEN 1 THEN 'image 1.jpg' WHEN 3 THEN 'image 2.jpg' WHEN 6 THEN 'image 3.jpg' WHEN 7 THEN 'image 4.jpg'
  WHEN 8 THEN 'image 5.jpg' WHEN 10 THEN 'image 6.jpg' WHEN 12 THEN 'image 7.jpg' WHEN 15 THEN 'image 8.jpg'
  WHEN 16 THEN 'image 9.jpg' WHEN 5 THEN 'image 10.jpg' ELSE NULL END;