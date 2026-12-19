# Ansible

O baseline verifica o Ubuntu 24.04, a identidade do convidado, o acesso SSH
não root e a saúde do SSH. Cria um arquivo de identificação versionado de
forma idempotente. Não altera SSH, rede, usuários existentes ou pacotes.

O inventário de exemplo está vazio por segurança. O inventário real deverá
ser privado, com um único host, usuário não root, hostname esperado e
machine-id confirmado pelo console. Não incluir senhas nem chaves privadas.

A preparação inicial da conta e sua chave pública será feita pelo console
durante a instalação autorizada do Ubuntu. O Ansible dependerá desse acesso
já funcional e de sudo restrito ao operador. Não desabilitar canais de
recuperação para liberar o baseline.

Quando Ansible estiver disponível, validar primeiro a sintaxe, sem acesso
ao convidado, usando a partir da raiz do projeto:

```bash
ansible-playbook -i ansible/inventory/lab.example.yml \
  ansible/playbooks/baseline.yml --syntax-check
```

Não executar o playbook real até autorização específica. O inventário vazio
não é aceitação do baseline, e `liel_apply=true` não substitui autorização.
O check-mode e a segunda execução real serão avaliados na integração.

Referência: [documentação dos módulos Ansible](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/index.html).
