provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "TP53-Day2-VPC" {
  cidr_block       = "16.0.0.0/16"
  instance_tenancy = "default"

  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name = "Day2"
  }
}

# Public Subnet

resource "aws_subnet" "public_subnet_1_tp53" {
  vpc_id                  = aws_vpc.TP53-Day2-VPC.id
  cidr_block              = "16.0.1.0/24"
  map_public_ip_on_launch = "true"
  availability_zone       = var.ZONE1

  tags = {
    "Name" = "Public_Subnet_1"
    "Day"  = "Day2"
  }
}

resource "aws_subnet" "public_subnet_2_tp53" {
  vpc_id                  = aws_vpc.TP53-Day2-VPC.id
  cidr_block              = "16.0.2.0/24"
  map_public_ip_on_launch = "true"
  availability_zone       = var.ZONE2

  tags = {
    "Name" = "Public_Subnet_2"
    "Day"  = "Day2"
  }
}

# Private Subnet

resource "aws_subnet" "private_subnet_1_tp53" {
  vpc_id                  = aws_vpc.TP53-Day2-VPC.id
  cidr_block              = "16.0.3.0/24"
  map_public_ip_on_launch = "false"
  availability_zone       = var.ZONE1

  tags = {
    "Name" = "Private_Subnet_1"
    "Day"  = "Day2"
  }
}

resource "aws_subnet" "private_subnet_2_tp53" {
  vpc_id                  = aws_vpc.TP53-Day2-VPC.id
  cidr_block              = "16.0.4.0/24"
  map_public_ip_on_launch = "false"
  availability_zone       = var.ZONE2

  tags = {
    "Name" = "Private_Subnet_2"
    "Day"  = "Day2"
  }
}

# Internet Gateway

resource "aws_internet_gateway" "IGW" {
  vpc_id = aws_vpc.TP53-Day2-VPC.id
  tags = {
    "Name" = "IGW"
    "Day"  = 2
  }
}

# Route table

resource "aws_route_table" "public_RT_tp53" {
  vpc_id = aws_vpc.TP53-Day2-VPC.id

  tags = {
    Name = "Public_RT"
  }
}

resource "aws_route" "internet_access" {
  route_table_id         = aws_route_table.public_RT_tp53.id
  destination_cidr_block = "0.0.0.0/0"
  gateway_id             = aws_internet_gateway.IGW.id
}

// Route table Association

resource "aws_route_table_association" "public_subnet_1a" {
  subnet_id      = aws_subnet.public_subnet_1_tp53.id
  route_table_id = aws_route_table.public_RT_tp53.id
}


resource "aws_route_table_association" "public_subnet_2b" {
  subnet_id      = aws_subnet.public_subnet_2_tp53.id
  route_table_id = aws_route_table.public_RT_tp53.id
}
