
with tb_media_qtde_descontos as (
	select avg(discount_count) as media_qtde_descontos 
	from steam_games
),

tb_cruzamentos as (
		select 
			case
				when price = 0 then 'Gratuíto'
				when price <= 20 then 'Barato'
				when price > 20 and price <= 50 then 'Medio'
				else 'Premium'
			end as tier,
			round(avg(estimated_owners_avg)) as volume_medio_vendas,
			round(sum(estimated_owners_avg * price)) as faturamento_total_estimado,
			round(avg(estimated_owners_avg * price)) as faturamento_medio_por_jogo,
			count(*) as volume_de_jogos,
			case 
			when discount_count > (select media_qtde_descontos from tb_media_qtde_descontos) then 'Acima da Média'
			else 'Abaixo da media'
		end as perfil_frequencia_desconto
	from steam_games
	group by tier, perfil_frequencia_desconto
)


select * from tb_cruzamentos
order by faturamento_medio_por_jogo DESC;