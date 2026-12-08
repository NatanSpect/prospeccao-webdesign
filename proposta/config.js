// Configuração padrão da Proposta Comercial.
// Edite os campos abaixo para personalizar com seus dados e cidade.
// Dica: você também pode personalizar para um cliente específico pela URL:
//   proposta/index.html?cliente=Clínica+Sorriso
window.PROPOSTA_CONFIG = {
  marca: "Seu Nome",
  submarca: "Webdesign",
  cidade: "Sua Cidade",
  uf: "UF",
  whatsapp: "", // Ex.: "5511999999999" (apenas números, com DDI 55 e DDD)
  instagram: "", // Ex.: "@seuperfil" (opcional)
  validadeDias: 15,
  pacotes: {
    landing: {
      nome: "Landing page",
      preco: "R$ 997",
      mensalidade: "R$ 79/mês",
      prazo: "até 7 dias úteis"
    },
    completo: {
      nome: "Site completo",
      preco: "R$ 2.497",
      mensalidade: "R$ 99/mês",
      prazo: "até 15 dias úteis"
    },
    sistema: {
      nome: "Site com sistema",
      preco: "R$ 4.497",
      mensalidade: "R$ 199/mês",
      prazo: "20 a 30 dias úteis"
    },
    semEntrada: {
      preco: "R$ 149",
      meses: 12
    }
  }
};
