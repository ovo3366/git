#!/bin/sh
if [ "$1" = "build" ];then
    mkdir /home/changsheng/project/project03383/project
    cp -a /home/changsheng/project/project03383/server/. /home/changsheng/project/project03383/project/
    cd /home/changsheng/project/project03383/project
    rm -rf /home/changsheng/project/project03383/server
    echo "执行成功"
fi
