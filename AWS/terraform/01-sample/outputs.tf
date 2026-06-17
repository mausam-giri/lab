output "vpc_arn" {
  value       = aws_vpc.TP53-Day2-VPC.arn
  description = "TP53-Day2-VPC ARN"
}

output "vpc_id" {
  value       = aws_vpc.TP53-Day2-VPC.id
  description = "TP53-Day2-VPC ID"
}