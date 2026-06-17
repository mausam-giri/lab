# Security Group for Public EC2 (SSH Access)

resource "aws_security_group" "public_ec2_sg" {
    name = "public-ec2-sg"
    description = "Allow SSH from internet"
    vpc_id = aws_vpc.TP53-Day2-VPC.id

    ingress {
        description = "SSH"
        from_port = 22
        to_port = 22
        protocol = "tcp"

        cidr_blocks = [ "0.0.0.0/0" ]   # My-IP can be used here
    }

    ingress {
        description = "HTTP"
        from_port   = 80
        to_port     = 80
        protocol    = "tcp"
        cidr_blocks = ["0.0.0.0/0"]
    }

    ingress {
        description = "HTTPS"
        from_port   = 443
        to_port     = 443
        protocol    = "tcp"
        cidr_blocks = ["0.0.0.0/0"]
    }

    egress {
        description = "All outbound IPv4"
        from_port   = 0
        to_port     = 0
        protocol    = "-1"
        cidr_blocks = ["0.0.0.0/0"]
    }

    egress {
        description      = "All outbound IPv6"
        from_port        = 0
        to_port          = 0
        protocol         = "-1"
        ipv6_cidr_blocks = ["::/0"]
    }

    tags = {
        Name = "Public-EC2-SG"
    }
}

# Security Group for SSM Managed Instances

resource "aws_security_group" "ssm_ec2_sg" {
  name        = "ssm-ec2-sg"
  description = "Managed through AWS Systems Manager"
  vpc_id      = aws_vpc.TP53-Day2-VPC.id

  # No ingress rules required

  egress {
    description = "All outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"

    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "SSM-EC2-SG"
  }
}