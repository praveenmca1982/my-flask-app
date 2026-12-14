drop database museum;
create database museum;
use museum;
create table stone_table
(
an_id int,
stone_name varchar(40),
doreg varchar(50),
color_of_stone varchar(40),
est_cost int,
weight int,
source varchar(40),
con_person varchar(40),
constraint anidpk primary key(an_id)
);

create table textiles_table
(
an_id int,
textile_name varchar(40),
doreg varchar(50),
color varchar(40),
length int,
fab_material varchar(40),
source varchar(40),
bidding varchar(40),
condition1 varchar(20),
rel_period varchar(40),
rec_from varchar(20),
constraint anidpd primary key(an_id)
);

create table museum_master
(
an_id int,
antiq_name varchar(40),
doreg varchar(50),
condition1 varchar(40),
source varchar(40),
estimated_cost int,
con_dept varchar(40),
con_person varchar(40),
mu_mem_id int,
mu_libmem_id int,
tkt_no int,
tkt_type varchar(20),
constraint anidpv primary key(an_id)
);

create table pottery_table
(
an_id int,
pottery_name varchar(40),
age int,
doreg varchar(50),
color varchar(40),
condition1 varchar(40),
est_cost int,
fut_life int,
type varchar(40),
source varchar(40),
constraint anidpr primary key(an_id)
);

create table jewellery_table
(
an_id int,
jewellery_name varchar(40),
doreg varchar(50),
weight int,
material varchar(40),
source varchar(40),
est_cost int,
rel_period varchar(40),
rec_from varchar(30),
constraint anidpj primary key(an_id)
);

create table sculpture_table
(
an_id int,
name varchar(40),
topic varchar(50),
color varchar(40),
weight int,
height int,
width int,
artist_name varchar(40),
condition1 varchar(30),
rel_period varchar(40),
con_dept varchar(40),
con_person varchar(20),
constraint anidps primary key(an_id)
);

create table basic_tkt_table
(
s_no int,
no_of_adult int,
amt_one_ad_tkt int,
no_of_children int,
amt_one_ch_tkt int,
tot_amt int,
date_of_visit varchar(40),
time varchar(40),
constraint anidpb primary key(s_no)
);

create table drama_tkt_table 
(
s_no int,
drama_name varchar(40),
hall_no int,
no_of_children int,
amt_one_ch_tkt int,
no_of_adult int,
amt_one_ad_tkt int,
date_of_visit varchar(40),
time varchar(40),
seat_no int,
tot_amt int,
constraint anidpd primary key(s_no)
);

create table combo_tkt_table 
(
s_no int,
drama_name varchar(40),
hall_no int,
no_of_children int,
amt_one_ch_tkt int,
no_of_adult int,
amt_one_ad_tkt int,
date_of_visit varchar(40),
time varchar(40),
seat_no int,
tot_amt int,
constraint anidpc primary key(s_no)
);

create table library_book_entry 
(
s_no int,
b_id int,
book_name varchar(40),
author varchar(40),
publication varchar(40),
date_of_purchase varchar(40),
date_of_entry varchar(40),
amt int,
purchased_from varchar(40),
con_dept varchar(40),
constraint anidpl primary key(s_no)
);

create table library_book_issue 
(
s_no int,
b_id int,
issued_book_name varchar(40),
author varchar(40),
issued_to varchar(40),
mu_libmem_id int,
date_of_issue varchar(40),
rec_back_date varchar(40),
revd_back varchar(40),
penalty int,
book_condition varchar(40),
constraint anidpb primary key(s_no)
);

create table library_lost_book
(
s_no int,
b_id int,
book_name varchar(40),
author varchar(40),
publication varchar(40),
price int,
constraint anidpz primary key(s_no)
);


create table library_cds_entry 
(
s_no int,
cd_id int,
cd_name varchar(40),
type varchar(40),
date_of_purchase varchar(40),
date_of_entry varchar(40),
amt int,
purchased_from varchar(40),
con_dept varchar(40),
constraint anidpy primary key(s_no)
);

create table library_cd_issue
(
s_no int,
cd_id int,
cd_name varchar(40),
type varchar(40),
issued_to varchar(40),
mu_libmem_id int,
date_of_issue varchar(40),
rec_back_date varchar(40),
revd_back varchar(40),
penalty int,
cd_condition varchar(40),
constraint anidpx primary key(s_no)
);

create table library_lost_cd
(
s_no int,
cd_id int,
cd_name varchar(40),
type varchar(40),
price int,
constraint anidpq primary key(s_no)
);

create table library_membership
(
mu_libmem_id int,
mem_name varchar(40),
address varchar(40),
age int,
sex varchar(40),
phone_no int,
amt_of_mem_card int,
validity varchar(40),
membership_for varchar(40),
constraint anidpg primary key(mu_libmem_id)
);

create table login
(
uname varchar(40),
pass varchar(40)
);

insert into login values('m','m');

create table museum_membership
(
mu_mem_id int,
mem_name varchar(40),
address varchar(40),
age int,
sex varchar(40),
phone_no int,
amt_of_mem_card int,
validity varchar(40),
membership_by varchar(40),
constraint anidph primary key(mu_mem_id)
);

create table museum_exhibition
(
s_no int,
exhi_name varchar(40),
sub varchar(40),
hall_no int,
exhi_incharge varchar(40),
no_of_days int,
date_from varchar(40),
date_to varchar(40),
constraint anidpi primary key(s_no)
);

