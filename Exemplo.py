import boto3

# Criar cliente EC2
ec2 = boto3.client('ec2')

# Criar instância EC2
instance = ec2.run_instances(
    ImageId='ami-12345678',  # ID da AMI
    InstanceType='t2.micro',
    MinCount=1,
    MaxCount=1,
    KeyName='minha-chave-aws'
)

print("Instância EC2 criada:", instance['Instances'][0]['InstanceId'])